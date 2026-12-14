#!/bin/sh
set -eu

umask 022
official_deb=${1:?pass the official harbortown DEB}
output=${2:?pass an output path}
digest=${3:?pass its SHA-256 digest}
url=${4:?pass the mirrored release URL}
case "$digest" in *[!0-9a-f]*) exit 2 ;; esac
test "${#digest}" -eq 64
case "$url" in
    https://github.com/yeager/debian-repo/releases/download/harbortownrollabout-v*) ;;
    *) exit 2 ;;
esac
printf '%s  %s\n' "$digest" "$official_deb" | sha256sum -c
test "$(dpkg-deb -f "$official_deb" Package)" = harbortown
test "$(dpkg-deb -f "$official_deb" Architecture)" = amd64
version=$(dpkg-deb -f "$official_deb" Version)
printf '%s\n' "$version" | grep -Eq '^[0-9]+\.[0-9]+\.[0-9]+([+]apt[0-9]+)?$'
case "$version" in
    *+apt*) package_version="$version" ;;
    *) package_version="$version+apt1" ;;
esac
dependencies=$(dpkg-deb -f "$official_deb" Depends)
installed_size=$(dpkg-deb -f "$official_deb" Installed-Size)
case "$installed_size" in ''|*[!0-9]*) echo 'Invalid upstream Installed-Size' >&2; exit 2 ;; esac
test "$installed_size" -gt 0
download_bytes=$(stat -c %s "$official_deb")
test "$download_bytes" -gt 0
download_mb=$(( (download_bytes + 999999) / 1000000 ))

work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
pkg="$work/package"
install -d "$pkg/DEBIAN" "$pkg/usr/bin" "$pkg/usr/share/applications" \
    "$pkg/usr/share/pixmaps" "$pkg/usr/share/doc/harbortown"
dpkg-deb -x "$official_deb" "$work/upstream"
for file in usr/share/applications/harbortown.desktop usr/share/pixmaps/harbortown.png usr/share/doc/harbortown/copyright; do
    install -m 0644 "$work/upstream/$file" "$pkg/$file"
done
cat > "$pkg/DEBIAN/control" <<CONTROL
Package: harbortown
Version: $package_version
Architecture: amd64
Maintainer: Daniel Nylander <yeager@users.noreply.github.com>
Section: games
Priority: optional
Depends: ca-certificates, curl${dependencies:+, $dependencies}
Installed-Size: $installed_size
Homepage: https://github.com/yeager/harbortownrollabout
Description: Harbor Town Rollabout driving game
 This package installs the verified game from the Debian repository's
 release assets. Initial setup downloads approximately $download_mb MB over HTTPS.
CONTROL

cat > "$pkg/usr/bin/harbortown" <<'LAUNCHER'
#!/bin/sh
exec /var/lib/harbortown/current/harbortown "$@"
LAUNCHER

cat > "$pkg/DEBIAN/postinst" <<POSTINST
#!/bin/sh
set -eu
[ "\${1:-}" = configure ] || exit 0

umask 022
state="\${DPKG_ROOT:-}/var/lib/harbortown"
release="$package_version"
install -d -m 0755 "\$state"
work=\$(mktemp -d "\$state/.install.XXXXXX")
trap 'rm -rf -- "\$work"' EXIT
if [ ! -x "\$state/\$release/harbortown" ] || [ ! -s "\$state/\$release/harbortown.pck" ]; then
    curl --fail --silent --show-error --location --retry 3 \\
        --proto '=https' --proto-redir '=https' \\
        --output "\$work/upstream.deb" '$url'
    printf '%s  %s\\n' '$digest' "\$work/upstream.deb" | sha256sum -c
    dpkg-deb -x "\$work/upstream.deb" "\$work/unpacked"
    payload="\$work/unpacked/usr/lib/harbortown"
    test -x "\$payload/harbortown"
    test -s "\$payload/harbortown.pck"
    rm -rf -- "\$state/\$release"
    mv -T -- "\$payload" "\$state/\$release"
fi
ln -sfnT -- "\$release" "\$state/current"
POSTINST

cat > "$pkg/DEBIAN/postrm" <<'POSTRM'
#!/bin/sh
set -eu
case "${1:-}" in
    remove|purge) rm -rf -- "${DPKG_ROOT:-}/var/lib/harbortown" ;;
esac
POSTRM

chmod 0755 "$pkg/usr/bin/harbortown" "$pkg/DEBIAN/postinst" "$pkg/DEBIAN/postrm"
dpkg-deb --root-owner-group --build "$pkg" "$output"
