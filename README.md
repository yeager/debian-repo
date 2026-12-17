# Nylander L10n Suite, Debian Repository

Debian and Ubuntu packages published via GitHub Pages.

[Browse the current package list](#package-list)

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

OBD2 Viewer is a GTK 4 OBD-II diagnostic viewer with a local demo mode, Swedish translations, vehicle records, and scan history. Install it after setting up the repository:

```bash
sudo apt install obd2-viewer
```

The DEB installs the GTK application. Demo Mode works without an adapter; physical adapter support requires python-OBD to be installed for the system Python.

## Package list

<!-- package-list:start -->

**166 package entries** from the APT index. Updated automatically on each import.

| Package | Version | Architecture |
| --- | --- | --- |
| `anpr-viewer` | `0.4.1-1` | `all` |
| `apt-changelog-viewer` | `0.1.9-1` | `all` |
| `aspell-sv` | `2026.12.17-1` | `all` |
| `asterics-board-editor` | `0.1.0-1` | `all` |
| `asterisk-prompt-sv-anton` | `0.1.0` | `all` |
| `autismappar` | `0.3.0-1` | `all` |
| `autopkgtest-runner` | `0.1.3` | `all` |
| `beloningskartan` | `0.1.8-1` | `all` |
| `berattarverkstan` | `0.1.1-1` | `all` |
| `bildordbok` | `0.3.6-1` | `all` |
| `bildquiz` | `1.0.1-1` | `all` |
| `bildschema` | `0.3.6-1` | `all` |
| `bildstod` | `0.4.9-1` | `all` |
| `bokstavsresan` | `0.1.2-1` | `all` |
| `breathingbuddy` | `0.1.0-1` | `all` |
| `build-log-analyzer` | `0.1.3` | `all` |
| `cert-watch` | `0.1.4-1` | `all` |
| `cldr-viewer` | `0.1.10-1` | `all` |
| `clipkeeper` | `0.2.1-1` | `all` |
| `codelingo` | `0.1.0-1` | `all` |
| `commonvoice-status` | `0.2.1-1` | `all` |
| `communityboard` | `0.1.0-1` | `all` |
| `cve-monitor` | `0.3.7-1` | `all` |
| `dagboken` | `0.1.0-1` | `all` |
| `ddtp-translate` | `0.14.4-1` | `all` |
| `debconf-translation-manager` | `0.7.0-1` | `all` |
| `debconf-translator` | `0.4.2-1` | `all` |
| `debian-installer-companion` | `0.1.3` | `all` |
| `debian-policy-checker` | `0.1.3` | `all` |
| `dep-graph-viewer` | `0.1.3` | `all` |
| `desktop-editor` | `0.2.10-1` | `all` |
| `easybank` | `0.1.0-1` | `all` |
| `efterharmaren` | `0.1.1-1` | `all` |
| `elementary-l10n` | `0.4.1-1` | `all` |
| `emergencycard` | `0.1.0-1` | `all` |
| `energimataren` | `0.1.0-1` | `all` |
| `fedora-l10n` | `0.2.10-1` | `all` |
| `firestaff` | `3.0.426` | `amd64` |
| `firestaff` | `3.0.426` | `arm64` |
| `firewall-manager` | `0.1.5-1` | `all` |
| `flaggleken` | `1.0.1-1` | `all` |
| `flashkort` | `1.0.0-1` | `all` |
| `fokuskompis` | `0.2.5` | `all` |
| `font-preview` | `0.2.10-1` | `all` |
| `foodhelper` | `0.1.0-1` | `all` |
| `formspelet` | `1.0.1-1` | `all` |
| `freeipa-manager` | `0.2.1-1` | `all` |
| `gettext-coverage` | `0.1.3` | `all` |
| `gir1.2-spiel-1.0` | `1.0.5-1` | `amd64` |
| `github-l10n` | `0.2.7` | `all` |
| `gnome-l10n` | `0.2.4` | `all` |
| `gnome-shell-extension-system-monitor` | `1.0.5-1` | `all` |
| `gnomojo` | `1.0.12` | `all` |
| `grammarbuddy` | `0.1.0-1` | `all` |
| `ha-l10n` | `0.2.5` | `all` |
| `harbortown` | `0.3.6+apt1` | `amd64` |
| `hardware` | `0.2.2-1` | `all` |
| `homehelper` | `0.1.0-1` | `all` |
| `hunspell-sv` | `3:2026.12.17-1` | `all` |
| `ilskehanteraren` | `0.1.0-1` | `all` |
| `iphone-import` | `0.1.1` | `all` |
| `kanslokartan` | `0.1.8-1` | `all` |
| `kladvaljaren` | `0.1.0-1` | `all` |
| `klocklararen` | `0.1.0-1` | `all` |
| `l10n-conv` | `1.0.9-2` | `all` |
| `l10n-glossary` | `0.2.11-1` | `all` |
| `l10n-lint` | `1.23.37-1` | `all` |
| `l10n-preview` | `0.2.8-1` | `all` |
| `langpack-inspector` | `0.2.10-1` | `all` |
| `levande-screensaver` | `0.1.0` | `all` |
| `lexiscan` | `0.1.0-1` | `all` |
| `libpiper` | `1.2.0-1` | `amd64` |
| `libretranslate-gui` | `0.2.8-1` | `all` |
| `libspiel-1.0-0` | `1.0.5-1` | `amd64` |
| `libspiel-dev` | `1.0.5-1` | `amd64` |
| `libvisio-ng` | `0.6.0-1` | `all` |
| `linguaedit` | `1.8.22` | `all` |
| `ljudjakten` | `1.0.1-1` | `all` |
| `ljudladan` | `0.1.7-1` | `all` |
| `ljudlotteriet` | `0.1.1-1` | `all` |
| `locale-tester` | `0.2.8-1` | `all` |
| `log-viewer` | `0.1.6-1` | `all` |
| `lp-bug-triager` | `0.1.3` | `all` |
| `lugnarummet` | `0.3.3-1` | `all` |
| `makebread` | `0.4.3-1` | `all` |
| `matlagaren` | `0.1.0-1` | `all` |
| `mediremind` | `0.1.0-1` | `all` |
| `meetinghelper` | `0.1.0-1` | `all` |
| `meningsbyggaren` | `0.1.0-1` | `all` |
| `mentor-dashboard` | `0.1.3` | `all` |
| `merge-o-matic-viewer` | `0.1.3` | `all` |
| `minnet` | `0.1.8-1` | `all` |
| `mittschema` | `0.1.6-1` | `all` |
| `moneyteacher` | `0.1.0-1` | `all` |
| `moodtracker` | `0.1.0-1` | `all` |
| `mqtt-dashboard` | `0.1.4-1` | `all` |
| `mqtt-inspector` | `0.2.4-1` | `all` |
| `mungymnastiken` | `0.1.1-1` | `all` |
| `new-queue-monitor` | `0.1.3` | `all` |
| `obd2-viewer` | `0.3.0` | `all` |
| `opencaptive` | `1.1.127` | `amd64` |
| `ordbyggaren` | `0.2.5-1` | `all` |
| `ordparaden` | `0.1.1-1` | `all` |
| `ordverk` | `0.7.1-1` | `all` |
| `ovningstavlan` | `0.1.0-1` | `all` |
| `packetlens` | `0.2.9-1` | `all` |
| `paintbrush` | `2.0.0-3` | `all` |
| `pauskollen` | `0.1.0-1` | `all` |
| `pcap-viewer` | `0.2.7-1` | `all` |
| `pecsbrada` | `0.3.6-1` | `all` |
| `pengakollen` | `0.1.0-1` | `all` |
| `piper-voice-sv-alma` | `1.0.0-1` | `all` |
| `po-diff` | `1.0.1-1` | `all` |
| `po-review-board` | `0.1.3` | `all` |
| `po-translate` | `1.6.3-1` | `all` |
| `process-explorer` | `0.1.5-1` | `all` |
| `project-eon` | `0.1.7-1` | `amd64` |
| `pronounceit` | `0.1.0-1` | `all` |
| `python3-fluent-syntax` | `0.19.0-1` | `all` |
| `python3-l10n-lint` | `1.21.4-1` | `all` |
| `python3-libvisio-ng` | `0.7.2-1` | `all` |
| `python3-svlang` | `0.2.2-1` | `all` |
| `raknestod` | `0.1.0-1` | `all` |
| `readaloud` | `0.1.0-1` | `all` |
| `regex-tester` | `0.1.5-1` | `all` |
| `release-notes-editor` | `0.1.3` | `all` |
| `rhvoice-language-swedish` | `0.1.0-1` | `all` |
| `rightsguide` | `0.1.0-1` | `all` |
| `rpm-policy-checker` | `0.1.0-1` | `all` |
| `rutinkompis` | `0.3.6-1` | `all` |
| `safewalk` | `0.1.0-1` | `all` |
| `samtalsstod` | `0.1.0-1` | `all` |
| `scummvm-gtk` | `0.2.3` | `all` |
| `sensorysafe` | `0.1.0-1` | `all` |
| `signal-lantern` | `0.1.0-1` | `all` |
| `signbridge` | `0.1.0-1` | `all` |
| `simplemail` | `0.1.0-1` | `all` |
| `skoldagen` | `1.0.0-1` | `all` |
| `sleepcoach` | `0.2.0-1` | `all` |
| `snap-l10n` | `0.2.13-1` | `all` |
| `socialaberattelser` | `0.1.8-1` | `all` |
| `speech-provider-piper` | `0.1.0-1` | `amd64` |
| `stegvisaren` | `0.1.0-1` | `all` |
| `storymaker` | `0.2.0-1` | `all` |
| `svlang` | `0.3.6-2` | `all` |
| `swedish-foss-terminology` | `20261217-1` | `all` |
| `swedish-tm` | `20261217-2` | `all` |
| `sysinfo-gtk` | `0.1.3` | `all` |
| `talrytmen` | `0.1.1-1` | `all` |
| `taskbreaker` | `0.1.0-1` | `all` |
| `tidskollen` | `0.2.5-1` | `all` |
| `tm-manager` | `0.2.13-1` | `all` |
| `tp-lint` | `1.8.4-2` | `all` |
| `tp-status` | `0.2.1-1` | `all` |
| `transitbuddy` | `0.1.0-1` | `all` |
| `transition-tracker` | `0.1.1` | `all` |
| `tts-tester` | `0.2.4-1` | `all` |
| `ubuntu-cloud-sync` | `0.4.2` | `all` |
| `ubuntu-l10n` | `0.3.16-1` | `all` |
| `ubuntu-start` | `0.3.58-1` | `all` |
| `valjaren` | `0.1.0-1` | `all` |
| `vsdview` | `0.6.3-1` | `all` |
| `waittimer` | `0.1.0-1` | `all` |
| `wifi-analyzer` | `0.1.37` | `all` |
| `zigbee-manager` | `0.1.5-1` | `all` |
| `zscaler-api-client` | `2.1.0` | `all` |

<!-- package-list:end -->
