#!/usr/bin/env python3
"""Import pinned DEB release assets, canonicalize the pool, and rebuild indexes."""
import hashlib, json, os, re, shutil, subprocess, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = json.loads((ROOT / "maintenance/release-assets.json").read_text())
POOL = ROOT / "pool"
POOL.mkdir(exist_ok=True)

def metadata(path):
    control = subprocess.check_output(["dpkg-deb", "-f", str(path)], text=True)
    fields = {}
    for line in control.splitlines():
        if line[:1].isspace() or ":" not in line:
            continue
        name, value = line.split(":", 1)
        fields[name] = value.strip()
    identity = tuple(fields.get(name, "") for name in ("Package", "Version", "Architecture"))
    if not all(identity) or not re.fullmatch(r"[a-z0-9][a-z0-9+.-]*", identity[0]):
        raise ValueError(f"Invalid DEB control metadata: {path}")
    return identity

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def canonical(path, identity):
    package = identity[0]
    name = path.name.removesuffix(".download")
    return POOL / "main" / package[0] / package / name

# Remove incomplete files left by an older importer that preserved its
# temporary .download suffix when moving packages into the pool.
for stale in POOL.rglob("*.deb.download"):
    stale.unlink()

# Migrate legacy packages beside indexes into pool so regenerated indexes keep them.
existing = {}
deb_paths = sorted(
    (path for path in ROOT.rglob("*.deb") if ".git" not in path.parts and not path.name.endswith(".download")),
    key=lambda path: (not path.is_relative_to(POOL), str(path)),
)
for path in deb_paths:
    identity = metadata(path)
    old = existing.get(identity)
    target = canonical(path, identity)
    if old:
        if sha256(old) != sha256(path):
            if old.is_relative_to(POOL) and not path.is_relative_to(POOL):
                print(f"Keeping indexed pool package and preserving differing legacy copy: {path}")
                continue
            raise ValueError(f"Conflicting existing DEB {identity}: {old}, {path}")
        if path != old:
            path.unlink()
        continue
    existing[identity] = path
    if path != target:
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() and sha256(target) != sha256(path):
            raise ValueError(f"Refusing to replace different package file: {target}")
        if target.exists():
            path.unlink()
        else:
            shutil.move(str(path), str(target))
        existing[identity] = target

imported = 0
verified = 0
asset_identities = set()
pinned_names = {}
skipped_conflicts = []
for asset in ASSETS:
    name = asset["name"]
    if not re.fullmatch(r"[A-Za-z0-9._+~-]+\.deb", name):
        raise ValueError(f"Unsafe asset filename: {name!r}")
    if not asset["url"].startswith(f"https://github.com/{asset['repo']}/releases/download/"):
        raise ValueError(f"Unexpected release URL: {asset['url']}")
    temp = POOL / (name + ".download")
    request = urllib.request.Request(asset["url"], headers={"User-Agent": "yeager-debian-repo-import/1"})
    with urllib.request.urlopen(request, timeout=180) as response, temp.open("wb") as stream:
        while chunk := response.read(1024 * 1024):
            stream.write(chunk)
    if temp.stat().st_size != asset["size"]:
        raise ValueError(f"Size mismatch for {asset['repo']}:{name}")
    expected_sha256 = asset["sha256"]
    if sha256(temp) != expected_sha256:
        raise ValueError(f"SHA-256 mismatch for {asset['repo']}:{name}")
    identity = metadata(temp)
    asset_identities.add(identity)
    pinned_names.setdefault(identity, set()).add(name)
    old = existing.get(identity)
    if old:
        if sha256(old) != sha256(temp):
            temp.unlink()
            relative_old = old.relative_to(ROOT)
            skipped_conflicts.append((asset, identity, relative_old))
            print(
                f"::warning title=Same-version DEB conflict::Skipping {asset['repo']}:{name}; "
                f"{identity[0]} {identity[1]} ({identity[2]}) already exists at {relative_old} "
                "with different contents."
            )
            continue
        temp.unlink()
        verified += 1
        continue
    target = canonical(temp, identity)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        raise ValueError(f"Refusing to overwrite unrelated package file: {target}")
    shutil.move(str(temp), str(target))
    existing[identity] = target
    imported += 1

# Preserve each architecture, including Architecture: all, independently.
def newer(left, right):
    result = subprocess.run(["dpkg", "--compare-versions", left, "gt", right])
    if result.returncode not in (0, 1):
        result.check_returncode()
    return result.returncode == 0

latest = {}
for package, version, arch in existing:
    key = package, arch
    if key not in latest or newer(version, latest[key]):
        latest[key] = version

retired = set()
for identity, path in list(existing.items()):
    package, version, arch = identity
    if newer(latest[package, arch], version):
        print(f"Retiring {path.name}")
        retired.update(pinned_names.get(identity, ()))
        asset_identities.discard(identity)
        path.unlink()
        del existing[identity]

# Differing legacy builds may also exist beside the old flat index.
for path in deb_paths:
    if path.is_relative_to(POOL) or not path.exists():
        continue
    package, version, arch = metadata(path)
    if newer(latest[package, arch], version):
        path.unlink()

if retired:
    remaining = [asset for asset in ASSETS if asset["name"] not in retired]
    (ROOT / "maintenance/release-assets.json").write_text(
        json.dumps(remaining, indent=2, ensure_ascii=False) + "\n"
    )

for arch in ("amd64", "arm64"):
    index_dir = ROOT / "dists/stable/main" / f"binary-{arch}"
    index_dir.mkdir(parents=True, exist_ok=True)
    all_packages = subprocess.check_output(["dpkg-scanpackages", "--multiversion", "pool", "/dev/null"], cwd=ROOT, text=True)
    if arch == "amd64":
        # The flat repository includes all architectures.
        (ROOT / "Packages").write_text(all_packages)
        for suffix, tool in (("gz", ["gzip", "-n"]), ("xz", ["xz"])):
            with (ROOT / f"Packages.{suffix}").open("wb") as stream:
                subprocess.run(tool + ["-9c", str(ROOT / "Packages")], stdout=stream, check=True)
    package_stanzas = []
    indexed_identities = set()
    for stanza in all_packages.split("\n\n"):
        fields = {}
        for line in stanza.splitlines():
            if line[:1].isspace() or ":" not in line:
                continue
            field, value = line.split(":", 1)
            fields[field] = value.strip()
        identity = tuple(fields.get(field, "") for field in ("Package", "Version", "Architecture"))
        if all(identity):
            if identity[2] in {arch, "all"}:
                package_stanzas.append(stanza)
                indexed_identities.add(identity)
    missing_assets = {
        identity for identity in asset_identities
        if identity[2] in {arch, "all"} and identity not in indexed_identities
    }
    if missing_assets:
        raise RuntimeError(
            f"Pinned DEB asset versions missing from {arch} index: "
            + ", ".join(" ".join(identity) for identity in sorted(missing_assets))
        )
    packages = "\n\n".join(package_stanzas) + "\n"
    (index_dir / "Packages").write_text(packages)
    with (index_dir / "Packages.gz").open("wb") as output:
        subprocess.run(["gzip", "-n", "-9c", str(index_dir / "Packages")], check=True, stdout=output)
    with (index_dir / "Packages.xz").open("wb") as output:
        subprocess.run(["xz", "-9e", "-c", str(index_dir / "Packages")], check=True, stdout=output)
shutil.rmtree(ROOT / "dists/stable/main/binary-all", ignore_errors=True)
print(
    f"Imported {imported} release DEBs; verified {verified}; skipped "
    f"{len(skipped_conflicts)} same-version content conflicts; indexed "
    f"{len(existing)} package versions for amd64/arm64"
)
if summary_path := os.environ.get("GITHUB_STEP_SUMMARY"):
    with open(summary_path, "a", encoding="utf-8") as summary:
        summary.write("## DEB import results\n\n")
        summary.write(f"- Imported: {imported}\n- Verified unchanged: {verified}\n")
        summary.write(f"- Skipped same-version content conflicts: {len(skipped_conflicts)}\n")
        if skipped_conflicts:
            summary.write("\n| Repository | Tag | Asset | Existing package | Indexed file |\n")
            summary.write("|---|---|---|---|---|\n")
            for asset, identity, old_path in skipped_conflicts:
                summary.write(
                    f"| `{asset['repo']}` | `{asset['tag']}` | `{asset['name']}` | "
                    f"`{identity[0]} {identity[1]} ({identity[2]})` | `{old_path}` |\n"
                )
