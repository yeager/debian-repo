#!/bin/sh
set -eu

umask 022
version=0.1.10
package_version="$version+apt1"
digest=075ab6bd2022446d43f2a503cc579bfe72e5b09a4fbab5e8310ce0f3df9bad5b
url="https://github.com/yeager/debian-repo/releases/download/harbortownrollabout-v$version/harbortown-$version-x86_64.deb"
official_deb=${1:?pass the official harbortown DEB}
output=${2:?pass an output path}
printf '%s  %s\n' "$digest" "$official_deb" | sha256sum -c
test "$(dpkg-deb -f "$official_deb" Package)" = harbortown
test "$(dpkg-deb -f "$official_deb" Version)" = "$version"
test "$(dpkg-deb -f "$official_deb" Architecture)" = amd64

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
Depends: ca-certificates, curl, fontconfig
Installed-Size: 484000
Homepage: https://github.com/yeager/harbortownrollabout
Description: Harbor Town Rollabout driving game
 This package installs the verified game from the Debian repository's
 release assets. Initial setup downloads approximately 434 MB over HTTPS.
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
release="$version"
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
