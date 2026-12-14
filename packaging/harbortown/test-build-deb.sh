#!/bin/sh
set -eu

work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
fixture="$work/fixture"
install -d "$fixture/DEBIAN" "$fixture/usr/lib/harbortown" \
    "$fixture/usr/share/applications" "$fixture/usr/share/pixmaps" \
    "$fixture/usr/share/doc/harbortown"
cat > "$fixture/DEBIAN/control" <<'CONTROL'
Package: harbortown
Version: 0.3.3
Architecture: amd64
Maintainer: Test <test@example.invalid>
Installed-Size: 1234
Depends: libx11-6
Description: Test fixture
 A small upstream package for metadata verification.
CONTROL
printf '#!/bin/sh\nexit 0\n' > "$fixture/usr/lib/harbortown/harbortown"
chmod 0755 "$fixture/usr/lib/harbortown/harbortown"
printf 'game-data\n' > "$fixture/usr/lib/harbortown/harbortown.pck"
printf '[Desktop Entry]\n' > "$fixture/usr/share/applications/harbortown.desktop"
printf 'icon\n' > "$fixture/usr/share/pixmaps/harbortown.png"
printf 'copyright\n' > "$fixture/usr/share/doc/harbortown/copyright"
dpkg-deb --root-owner-group --build "$fixture" "$work/upstream.deb" >/dev/null
digest=$(sha256sum "$work/upstream.deb" | cut -d ' ' -f 1)
sh "$(dirname "$0")/build-deb.sh" "$work/upstream.deb" "$work/wrapper.deb" "$digest" \
    'https://github.com/yeager/debian-repo/releases/download/harbortownrollabout-v0.3.3/upstream.deb' >/dev/null
test "$(dpkg-deb -f "$work/wrapper.deb" Installed-Size)" = 1234
test "$(dpkg-deb -f "$work/wrapper.deb" Version)" = 0.3.3+apt1
test "$(dpkg-deb -f "$work/wrapper.deb" Depends)" = 'ca-certificates, curl, libx11-6'
expected_mb=$(( ($(stat -c %s "$work/upstream.deb") + 999999) / 1000000 ))
dpkg-deb -f "$work/wrapper.deb" Description | grep -Fq \
    "Initial setup downloads approximately $expected_mb MB over HTTPS."
printf 'Harbortown wrapper metadata follows upstream size and dependencies.\n'
