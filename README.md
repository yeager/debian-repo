# Nylander L10n Suite, Debian Repository

Debian and Ubuntu packages published via GitHub Pages.

The repository contains packages including:
- ANPR Viewer
- Apt Changelog Viewer
- PaintBrush
- Signal Lantern
- and other localization/development tools

## Setup

Repository metadata now uses the replacement signing key with fingerprint
`C7982569D1DCC5468A072D94D7B45ED27B9EBB63`. <!-- gitleaks:allow --> The previous key is retired. Verify the downloaded key with
`gpg --show-keys --with-fingerprint /tmp/yeager-repo-key.asc` and confirm its
fingerprint before installing it. Existing users must install the new key
before running `sudo apt update`.

```bash
wget -qO /tmp/yeager-repo-key.asc https://yeager.github.io/debian-repo/yeager-repo-key.asc
sudo install -m 0644 /tmp/yeager-repo-key.asc /usr/share/keyrings/yeager-repo.asc
echo 'deb [signed-by=/usr/share/keyrings/yeager-repo.asc] https://yeager.github.io/debian-repo stable main' | sudo tee /etc/apt/sources.list.d/yeager.list
sudo apt update
```

If you already use this repository, replace the old key before running
`sudo apt update`:

```bash
wget -qO /tmp/yeager-repo-key.asc https://yeager.github.io/debian-repo/yeager-repo-key.asc
gpg --show-keys --with-fingerprint /tmp/yeager-repo-key.asc
sudo install -m 0644 /tmp/yeager-repo-key.asc /usr/share/keyrings/yeager-repo.asc
sudo apt update
```

## Install Harbor Town Rollabout

Harbor Town Rollabout is available for Debian and Ubuntu on amd64. Its signed
APT index is published in this repository's release assets. Add the separate
source below even if you already use the main Yeager APT source. Both sources
use the same signing key.

```bash
wget -qO /tmp/yeager-repo-key.asc https://yeager.github.io/debian-repo/yeager-repo-key.asc
sudo install -m 0644 /tmp/yeager-repo-key.asc /usr/share/keyrings/yeager-repo.asc
echo 'deb [arch=amd64 signed-by=/usr/share/keyrings/yeager-repo.asc] https://github.com/yeager/debian-repo/releases/download/harbortownrollabout-v0.1.10/ ./' | sudo tee /etc/apt/sources.list.d/harbortown.list
sudo apt update
sudo apt install harbortown
```

This source selects version 0.1.10. See [the release in this repository](https://github.com/yeager/debian-repo/releases/tag/harbortownrollabout-v0.1.10).

## Install Signal Lantern

```bash
sudo apt install signal-lantern
```

## Ubuntu desktop apps

The repository also provides these Ubuntu-focused desktop tools:

| Package | Purpose |
| --- | --- |
| `ubuntu-start` | First-run, hardware, accessibility, network and security guidance |
| `ubuntu-l10n` | Ubuntu and Launchpad translation statistics |
| `wifi-analyzer` | Wi-Fi signal and channel analysis |
| `apt-changelog-viewer` | Installed package changelogs and security references |

Install them together with:

```bash
sudo apt install ubuntu-start ubuntu-l10n wifi-analyzer apt-changelog-viewer
```

## Notes

- Repository URL: <https://yeager.github.io/debian-repo>
- Packages index is published as `Packages`, `Packages.gz`, and `Packages.xz`
- `InRelease` and `Release.gpg` are published for signed metadata
- GitHub Pages limits a published site to 1 GB. The import workflow checks the
  generated artifact before publishing; larger package archives need a separate
  package host.

## Svenska språkverktyg

The following packages are available for direct download. They are built from
the repaired upstream sources and work on any architecture with Python 3.10+:

| Package | Version | Download |
| --- | --- | --- |
| svlang | 0.3.0-1 | [DEB](https://yeager.github.io/debian-repo/pool/main/s/svlang/svlang_0.3.0-1_all.deb) |
| hunspell-sv | 3:2026.12.05-1 | [DEB](https://yeager.github.io/debian-repo/pool/main/h/hunspell-sv/hunspell-sv_2026.12.05-1_all.deb) |
| swedish-tm | 20260918-1 | [DEB](https://yeager.github.io/debian-repo/pool/main/s/swedish-tm/swedish-tm_20260918-1_all.deb) |
| swedish-foss-terminology | 20260918-1 | [DEB](https://yeager.github.io/debian-repo/pool/main/s/swedish-foss-terminology/swedish-foss-terminology_20260918-1_all.deb) |
| po-translate | 1.6.1 | [DEB](https://yeager.github.io/debian-repo/pool/main/p/po-translate/po-translate_1.6.1_all.deb) |

Install a downloaded package with `sudo apt install ./PACKAGE_FILE.deb`.
The translation memory and terminology data are installed under
`/usr/share/swedish-tm/` and `/usr/share/swedish-foss-terminology/` respectively.
The svlang package includes both lexicons and fixes false unknown-word reports
for words that are absent from the frequency list but present in a lexicon.

Source commits and package SHA-256 checksums are recorded in
[`maintenance/swedish-tools-20260918.json`](maintenance/swedish-tools-20260918.json).
The [shared RPM/DEB build recipe](https://github.com/yeager/rpm-repo/blob/main/packaging/build-swedish-tools.py)
pins and verifies the source files before building both package formats.

`po-translate` 1.6.1 bevarar pluralformer och lämnar katalogen oförändrad när
en översättningstjänst misslyckas eller ändrar platshållare.
## Install OBD2 Viewer

OBD2 Viewer 0.3.0 is a GTK 4 OBD-II diagnostic viewer with a local demo mode, Swedish translations, vehicle records, and scan history. Install it after setting up the repository:

```bash
sudo apt install obd2-viewer
```

The DEB installs the GTK application. Demo Mode works without an adapter; physical adapter support requires python-OBD to be installed for the system Python.
