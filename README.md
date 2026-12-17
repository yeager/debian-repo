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

With the standard signed `stable main` source configured, install the game on amd64:

```bash
sudo apt update
sudo apt install harbortown
```

The installer downloads and verifies about 434 MB from this repository's release assets.
The full package is also available for [direct download](https://github.com/yeager/debian-repo/releases).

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

## Swedish language tools

```bash
sudo apt install ordverk svlang hunspell-sv aspell-sv swedish-tm swedish-foss-terminology po-translate
```

The mirror keeps the newest version of each package per architecture.
Imports compare package metadata using native version ordering and remove
superseded release pins. Upstream GitHub release assets are unaffected.
See [the active release manifest](maintenance/release-assets.json) for pinned downloads.

## Install OBD2 Viewer

OBD2 Viewer 0.3.0 is a GTK 4 OBD-II diagnostic viewer with a local demo mode, Swedish translations, vehicle records, and scan history. Install it after setting up the repository:

```bash
sudo apt install obd2-viewer
```

The DEB installs the GTK application. Demo Mode works without an adapter; physical adapter support requires python-OBD to be installed for the system Python.
