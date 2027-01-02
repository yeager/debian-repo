# Nylander L10n Suite, Debian Repository


## Localization tool releases

The scheduled import refreshes release pins for l10n-lint, svlang, hunspell-sv,
swedish-foss-terminology and l10n-conv. Available binary DEB packages are
verified by SHA-256 and indexed by the repository workflow. If a release has no
packages yet, the previous pins remain in use.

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

Package mirror links point to the packaged file when no public source repository is known.

| Package | Version | Architecture | Description | GitHub |
| --- | --- | --- | --- | --- |
| `anpr-viewer` | `0.4.1-1` | `all` | GTK4 license plate recognition from video streams and files | [yeager/anpr-viewer](https://github.com/yeager/anpr-viewer) |
| `apt-changelog-viewer` | `0.1.9-1` | `all` | GTK4 changelog viewer with security reference highlighting | [yeager/apt-changelog-viewer](https://github.com/yeager/apt-changelog-viewer) |
| `aspell-sv` | `2026.12.17-1` | `all` | Swedish dictionary for GNU Aspell | [yeager/aspell-sv](https://github.com/yeager/aspell-sv) |
| `asterics-board-editor` | `0.1.0-1` | `all` | GTK4/Adwaita visual editor for AAC communication boards | [yeager/asterics-board-editor](https://github.com/yeager/asterics-board-editor) |
| `asterisk-prompt-sv-anton` | `0.1.0` | `all` | Swedish Asterisk and FreePBX prompts, anton voice | [yeager/asterisk-prompts-sv](https://github.com/yeager/asterisk-prompts-sv) |
| `autismappar` | `0.3.0-1` | `all` | Autism Apps - Communication and Learning Tools | [yeager/autismapps](https://github.com/yeager/autismapps) |
| `autopkgtest-runner` | `0.1.3` | `all` | GTK4 frontend for autopkgtest Debian test framework | [yeager/autopkgtest-runner](https://github.com/yeager/autopkgtest-runner) |
| `beloningskartan` | `0.1.8-1` | `all` | Visual reward system with stars and goals | [yeager/beloningskartan](https://github.com/yeager/beloningskartan) |
| `berattarverkstan` | `0.1.1-1` | `all` | Narrative building and story sequencing for language therapy | [yeager/berattarverkstan](https://github.com/yeager/berattarverkstan) |
| `bildordbok` | `0.3.6-1` | `all` | Picture dictionary with ARASAAC images | [yeager/bildordbok](https://github.com/yeager/bildordbok) |
| `bildquiz` | `1.0.1-1` | `all` | Picture quiz for matching images and words | [yeager/bildquiz](https://github.com/yeager/bildquiz) |
| `bildschema` | `0.3.6-1` | `all` | Visual daily schedule with image support for children with autism | [yeager/bildschema](https://github.com/yeager/bildschema) |
| `bildstod` | `0.4.9-1` | `all` | Visual schedule and picture support tool with ARASAAC integration | [yeager/bildstod](https://github.com/yeager/bildstod) |
| `bokstavsresan` | `0.1.2-1` | `all` | Phonetics and letter learning game for children with dyspraxia | [yeager/bokstavsresan](https://github.com/yeager/bokstavsresan) |
| `breathingbuddy` | `0.1.0-1` | `all` | Guided breathing exercises with animated cues | [yeager/BreathingBuddy](https://github.com/yeager/BreathingBuddy) |
| `build-log-analyzer` | `0.1.3` | `all` | GTK4 sbuild and pbuilder log analyzer with error highlighting | [yeager/build-log-analyzer](https://github.com/yeager/build-log-analyzer) |
| `cert-watch` | `0.1.4-1` | `all` | Monitor TLS certificate expiration dates | [yeager/cert-watch](https://github.com/yeager/cert-watch) |
| `cldr-viewer` | `0.1.10-1` | `all` | GTK4/Adwaita app to visualize Unicode CLDR locale data completeness | [yeager/cldr-viewer](https://github.com/yeager/cldr-viewer) |
| `clipkeeper` | `0.2.1-1` | `all` | GTK4 clipboard manager for Linux | [yeager/clipkeeper](https://github.com/yeager/clipkeeper) |
| `codelingo` | `0.1.0-1` | `all` | Learn programming with Swedish commands | [yeager/CodeLingo](https://github.com/yeager/CodeLingo) |
| `commonvoice-status` | `0.2.1-1` | `all` | View Mozilla Common Voice recording statistics per language | [yeager/commonvoice-status](https://github.com/yeager/commonvoice-status) |
| `communityboard` | `0.1.0-1` | `all` | Local community noticeboard | [yeager/CommunityBoard](https://github.com/yeager/CommunityBoard) |
| `cve-monitor` | `0.3.7-1` | `all` | Monitor CVE vulnerabilities for installed system packages | [yeager/cve-monitor](https://github.com/yeager/cve-monitor) |
| `dagboken` | `0.1.0-1` | `all` | Picture diary for children with autism | [yeager/dagboken](https://github.com/yeager/dagboken) |
| `ddtp-translate` | `0.14.7-1` | `all` | Translate Debian package descriptions via DDTP | [yeager/ddtp-translate](https://github.com/yeager/ddtp-translate) |
| `debconf-translation-manager` | `0.7.0-1` | `all` | GTK4 tool for managing Debconf template translations | [yeager/debconf-translation-manager](https://github.com/yeager/debconf-translation-manager) |
| `debconf-translator` | `0.4.2-1` | `all` | GTK4/Adwaita tool for managing Debconf template translations | [yeager/debconf-translator](https://github.com/yeager/debconf-translator) |
| `debian-installer-companion` | `0.1.3` | `all` | GTK4 Debian installation companion with hardware checks | [yeager/debian-installer-companion](https://github.com/yeager/debian-installer-companion) |
| `debian-policy-checker` | `0.1.3` | `all` | GTK4 Debian Policy Manual validator with fix suggestions | [yeager/debian-policy-checker](https://github.com/yeager/debian-policy-checker) |
| `dep-graph-viewer` | `0.1.3` | `all` | GTK4 dependency graph viewer for .deb packages | [yeager/dep-graph-viewer](https://github.com/yeager/dep-graph-viewer) |
| `desktop-editor` | `0.2.10-1` | `all` | Visual editor for .desktop files with preview, validation, and translation management | [yeager/desktop-editor](https://github.com/yeager/desktop-editor) |
| `easybank` | `0.1.0-1` | `all` | Visual budgeting with pictograms | [yeager/EasyBank](https://github.com/yeager/EasyBank) |
| `efterharmaren` | `0.1.1-1` | `all` | Speech imitation and motor planning exercises for dyspraxia | [yeager/efterharmaren](https://github.com/yeager/efterharmaren) |
| `elementary-l10n` | `0.4.1-1` | `all` | Translation status viewer for Weblate-hosted projects | [yeager/elementary-l10n](https://github.com/yeager/elementary-l10n) |
| `emergencycard` | `0.1.0-1` | `all` | Digital emergency information card | [yeager/EmergencyCard](https://github.com/yeager/EmergencyCard) |
| `energimataren` | `0.1.0-1` | `all` | Visual energy level tracker for children with NPF | [yeager/energimataren](https://github.com/yeager/energimataren) |
| `fedora-l10n` | `0.2.10-1` | `all` | View Fedora translation progress via Weblate API | [yeager/fedora-l10n](https://github.com/yeager/fedora-l10n) |
| `firestaff` | `3.0.600` | `amd64` | Firestaff native Dungeon Master engine | [yeager/firestaff](https://github.com/yeager/firestaff) |
| `firestaff` | `3.0.600` | `arm64` | Firestaff native Dungeon Master engine | [yeager/firestaff](https://github.com/yeager/firestaff) |
| `firewall-manager` | `0.1.5-1` | `all` | Firewall Manager — GTK4/Adwaita frontend for UFW | [yeager/firewall-manager](https://github.com/yeager/firewall-manager) |
| `flaggleken` | `1.0.1-1` | `all` | Learn to recognize national flags | [yeager/flaggleken](https://github.com/yeager/flaggleken) |
| `flashkort` | `1.0.0-1` | `all` | Flashcard Fun - Interactive flashcard learning app | [yeager/flashkort](https://github.com/yeager/flashkort) |
| `fokuskompis` | `0.2.5` | `all` | Focus &amp; task manager for people with ADHD and autism | [yeager/fokuskompis](https://github.com/yeager/fokuskompis) |
| `font-preview` | `0.2.10-1` | `all` | A better font viewer for Linux — preview, compare, and analyze Unicode coverage | [yeager/font-preview](https://github.com/yeager/font-preview) |
| `foodhelper` | `0.1.0-1` | `all` | Illustrated food diary for selective eaters | [yeager/FoodHelper](https://github.com/yeager/FoodHelper) |
| `formspelet` | `1.0.1-1` | `all` | Practice recognizing shapes | [yeager/formspelet](https://github.com/yeager/formspelet) |
| `freeipa-manager` | `0.2.1-1` | `all` | GTK4/Adwaita GUI and CLI for managing FreeIPA servers | [yeager/freeipa-manager](https://github.com/yeager/freeipa-manager) |
| `gettext-coverage` | `0.1.3` | `all` | GTK4 app showing translation coverage per package in a distribution | [yeager/gettext-coverage](https://github.com/yeager/gettext-coverage) |
| `gir1.2-spiel-1.0` | `1.0.5-1` | `amd64` | GObject introspection data for libspiel | [yeager/libspiel](https://github.com/yeager/libspiel) |
| `github-l10n` | `0.2.7` | `all` | Scan popular GitHub repos for missing translations | [yeager/github-l10n](https://github.com/yeager/github-l10n) |
| `gnome-l10n` | `0.2.4` | `all` | GTK4/Adwaita translation statistics viewer for GNOME | [yeager/gnome-l10n](https://github.com/yeager/gnome-l10n) |
| `gnome-shell-extension-system-monitor` | `1.0.5-1` | `all` | CPU, memory, and network monitor for GNOME Shell | [yeager/system-monitor-extension](https://github.com/yeager/system-monitor-extension) |
| `gnomojo` | `1.0.12` | `all` | GNOME camera studio with live effects, scene backgrounds and virtual camera output | [yeager/gnomojo](https://github.com/yeager/gnomojo) |
| `grammarbuddy` | `0.1.0-1` | `all` | Practice Swedish grammar with explained corrections | [yeager/GrammarBuddy](https://github.com/yeager/GrammarBuddy) |
| `ha-l10n` | `0.2.5` | `all` | Home Assistant translation status dashboard | [yeager/ha-l10n](https://github.com/yeager/ha-l10n) |
| `harbortown` | `0.3.13+apt1` | `amd64` | Harbor Town Rollabout driving game | [yeager/harbortownrollabout](https://github.com/yeager/harbortownrollabout) |
| `hardware` | `0.2.2-1` | `all` | GNOME app for hardware and driver inventory | [yeager/hardware](https://github.com/yeager/hardware) |
| `homehelper` | `0.1.0-1` | `all` | Visual instructions for household tasks | [yeager/HomeHelper](https://github.com/yeager/HomeHelper) |
| `hunspell-sv` | `3:2026.12.29-1` | `all` | Swedish spelling dictionary for Hunspell | [yeager/hunspell-sv](https://github.com/yeager/hunspell-sv) |
| `ilskehanteraren` | `0.1.0-1` | `all` | Step-by-step anger management for children with NPF | [yeager/ilskehanteraren](https://github.com/yeager/ilskehanteraren) |
| `iphone-import` | `0.1.1` | `all` | Browse and import media from an iPhone on GNOME | [yeager/iphone-import](https://github.com/yeager/iphone-import) |
| `kanslokartan` | `0.1.8-1` | `all` | Emotion recognition and journal for autism and ADHD | [yeager/kanslokartan](https://github.com/yeager/kanslokartan) |
| `kladvaljaren` | `0.1.0-1` | `all` | Choose clothes by weather for children | [yeager/kladvaljaren](https://github.com/yeager/kladvaljaren) |
| `klocklararen` | `0.1.0-1` | `all` | Learn to read the clock for children with IF | [yeager/klocklararen](https://github.com/yeager/klocklararen) |
| `l10n-conv` | `1.0.11-2` | `all` | Convert, validate and compile localization files | [yeager/l10n-conv](https://github.com/yeager/l10n-conv) |
| `l10n-glossary` | `0.2.11-1` | `all` | Glossary editor for localization — manage term lists, flag inconsistencies | [yeager/l10n-glossary](https://github.com/yeager/l10n-glossary) |
| `l10n-lint` | `1.23.39-1` | `all` | Linter for localization files (.po, .ts, .xlf/.xliff, .json, .arb, .toml, .resx) | [yeager/l10n-lint](https://github.com/yeager/l10n-lint) |
| `l10n-preview` | `0.2.8-1` | `all` | Preview PO/TS translations in simulated UI elements | [yeager/l10n-preview](https://github.com/yeager/l10n-preview) |
| `langpack-inspector` | `0.2.10-1` | `all` | GTK4/Adwaita app to inspect Ubuntu language packs and find missing translations | [yeager/langpack-inspector](https://github.com/yeager/langpack-inspector) |
| `levande-screensaver` | `0.1.0` | `all` | Animated screensavers for GNOME | [yeager/levande-screensaver](https://github.com/yeager/levande-screensaver) |
| `lexiscan` | `0.1.0-1` | `all` | Look up words from other applications | [yeager/LexiScan](https://github.com/yeager/LexiScan) |
| `libpiper` | `1.2.0-1` | `amd64` | Piper neural text-to-speech library | [rhasspy/piper](https://github.com/rhasspy/piper) |
| `libretranslate-gui` | `0.2.8-1` | `all` | GTK4/Adwaita translation assistant using LibreTranslate API | [yeager/libretranslate-gui](https://github.com/yeager/libretranslate-gui) |
| `libspiel-1.0-0` | `1.0.5-1` | `amd64` | Speech synthesis client library | [yeager/libspiel](https://github.com/yeager/libspiel) |
| `libspiel-dev` | `1.0.5-1` | `amd64` | Development files for libspiel | [yeager/libspiel](https://github.com/yeager/libspiel) |
| `libvisio-ng` | `0.6.0-1` | `all` | Python library for parsing Microsoft Visio files | [yeager/libvisio-ng](https://github.com/yeager/libvisio-ng) |
| `linguaedit` | `1.8.22` | `all` | Edit PO, TS, XLIFF and other translation formats | [yeager/linguaedit](https://github.com/yeager/linguaedit) |
| `ljudjakten` | `1.0.1-1` | `all` | Identify sounds in a listening game | [yeager/ljudjakten](https://github.com/yeager/ljudjakten) |
| `ljudladan` | `0.1.7-1` | `all` | Sound sensitivity tool with custom sound profiles | [yeager/ljudladan](https://github.com/yeager/ljudladan) |
| `ljudlotteriet` | `0.1.1-1` | `all` | Sound discrimination and phoneme lottery for speech therapy | [yeager/ljudlotteriet](https://github.com/yeager/ljudlotteriet) |
| `locale-tester` | `0.2.8-1` | `all` | GTK4/Adwaita app for testing and comparing locale behavior on Linux | [yeager/locale-tester](https://github.com/yeager/locale-tester) |
| `log-viewer` | `0.1.6-1` | `all` | GTK4 journalctl frontend | [yeager/log-viewer](https://github.com/yeager/log-viewer) |
| `lp-bug-triager` | `0.1.3` | `all` | GTK4 Launchpad bug triage tool with NLP classification | [yeager/lp-bug-triager](https://github.com/yeager/lp-bug-triager) |
| `lugnarummet` | `0.3.3-1` | `all` | Sensory regulation and calming strategies for autism and ADHD | [yeager/lugnarummet](https://github.com/yeager/lugnarummet) |
| `makebread` | `0.4.3-1` | `all` | Bread recipe manager | [yeager/makebread](https://github.com/yeager/makebread) |
| `matlagaren` | `0.1.0-1` | `all` | Step-by-step cooking recipes for children | [yeager/matlagaren](https://github.com/yeager/matlagaren) |
| `mediremind` | `0.1.0-1` | `all` | Medication reminders with images and audio | [yeager/MediRemind](https://github.com/yeager/MediRemind) |
| `meetinghelper` | `0.1.0-1` | `all` | Visual support for planning meetings | [yeager/MeetingHelper](https://github.com/yeager/MeetingHelper) |
| `meningsbyggaren` | `0.1.0-1` | `all` | Build sentences with symbols for children with language disorders | [yeager/meningsbyggaren](https://github.com/yeager/meningsbyggaren) |
| `mentor-dashboard` | `0.1.3` | `all` | GTK4 Debian Mentors dashboard for package review and sponsorship | [yeager/mentor-dashboard](https://github.com/yeager/mentor-dashboard) |
| `merge-o-matic-viewer` | `0.1.3` | `all` | GTK4 merge helper for Ubuntu-Debian synchronization | [yeager/merge-o-matic-viewer](https://github.com/yeager/merge-o-matic-viewer) |
| `minnet` | `0.1.8-1` | `all` | Working memory training games for autism and ADHD | [yeager/minnet](https://github.com/yeager/minnet) |
| `mittschema` | `0.1.6-1` | `all` | Weekly visual schedule with school integration | [yeager/mittschema](https://github.com/yeager/mittschema) |
| `moneyteacher` | `0.1.0-1` | `all` | Practice payments with a virtual cash register | [yeager/MoneyTeacher](https://github.com/yeager/MoneyTeacher) |
| `moodtracker` | `0.1.0-1` | `all` | Track daily moods with pictograms | [yeager/MoodTracker](https://github.com/yeager/MoodTracker) |
| `mqtt-dashboard` | `0.1.4-1` | `all` | MQTT device dashboard | [yeager/mqtt-dashboard](https://github.com/yeager/mqtt-dashboard) |
| `mqtt-inspector` | `0.2.4-1` | `all` | MQTT message inspector for IoT | [yeager/mqtt-inspector](https://github.com/yeager/mqtt-inspector) |
| `mungymnastiken` | `0.1.1-1` | `all` | Oral motor exercises for speech and verbal dyspraxia | [yeager/mungymnastiken](https://github.com/yeager/mungymnastiken) |
| `new-queue-monitor` | `0.1.3` | `all` | GTK4 monitor for Debian FTP NEW queue with notifications | [yeager/new-queue-monitor](https://github.com/yeager/new-queue-monitor) |
| `obd2-viewer` | `0.3.0` | `all` | OBD2 diagnostic data viewer and logger | [yeager/obd2-viewer](https://github.com/yeager/obd2-viewer) |
| `opencaptive` | `1.1.127` | `amd64` | Reimplementation of Captive and Liberation: Captive 2 | [yeager/OpenCaptive](https://github.com/yeager/OpenCaptive) |
| `ordbyggaren` | `0.2.5-1` | `all` | Word building exercise app | [yeager/ordbyggaren](https://github.com/yeager/ordbyggaren) |
| `ordparaden` | `0.1.1-1` | `all` | Word sequencing and articulation practice for CAS | [yeager/ordparaden](https://github.com/yeager/ordparaden) |
| `ordverk` | `0.7.1-1` | `all` | Swedish translation workbench for Linux | [yeager/ordverk](https://github.com/yeager/ordverk) |
| `ovningstavlan` | `0.1.0-1` | `all` | Practice board with visual feedback for children | [yeager/ovningstavlan](https://github.com/yeager/ovningstavlan) |
| `packetlens` | `0.2.9-1` | `all` | GTK4 network packet analyzer and PCAP viewer | [yeager/pcap-viewer](https://github.com/yeager/pcap-viewer) |
| `paintbrush` | `2.0.0-3` | `all` | Professional painting and image editing application for Linux | [yeager/paintbrush](https://github.com/yeager/paintbrush) |
| `pauskollen` | `0.1.0-1` | `all` | Visual timer and regulation exercises for children with ADHD | [yeager/pauskollen](https://github.com/yeager/pauskollen) |
| `pcap-viewer` | `0.2.7-1` | `all` | GTK4 network capture analyzer with protocol stats | [yeager/pcap-viewer](https://github.com/yeager/pcap-viewer) |
| `pecsbrada` | `0.3.6-1` | `all` | Digital PECS communication board with text-to-speech | [yeager/pecsbrada](https://github.com/yeager/pecsbrada) |
| `pengakollen` | `0.1.0-1` | `all` | Learn about money for children with IF | [yeager/pengakollen](https://github.com/yeager/pengakollen) |
| `piper-voice-sv-alma` | `1.0.0-1` | `all` | Swedish TTS voice for Piper - Alma (medium quality) | [yeager/speech-provider-piper](https://github.com/yeager/speech-provider-piper) |
| `po-diff` | `1.0.1-1` | `all` | Compare PO/TS translation files | [yeager/po-diff](https://github.com/yeager/po-diff) |
| `po-review-board` | `0.1.3` | `all` | GTK4 app for reviewing .po translations with diff view, comments and approval | [yeager/po-review-board](https://github.com/yeager/po-review-board) |
| `po-translate` | `1.6.3-1` | `all` | Translate PO files using multiple translation services | [yeager/po-translate](https://github.com/yeager/po-translate) |
| `process-explorer` | `0.1.5-1` | `all` | GTK4 process explorer - htop in a GUI | [yeager/process-explorer](https://github.com/yeager/process-explorer) |
| `project-eon` | `0.1.7-1` | `amd64` | SDL3 re-implementation project for Millennium 2.2 and Deuteros | [yeager/project-eon](https://github.com/yeager/project-eon) |
| `pronounceit` | `0.1.0-1` | `all` | Practice pronunciation with visual feedback | [yeager/PronounceIt](https://github.com/yeager/PronounceIt) |
| `python3-fluent-syntax` | `0.19.0-1` | `all` | Parser for Mozilla Fluent translations | [projectfluent/python-fluent](https://github.com/projectfluent/python-fluent) |
| `python3-l10n-lint` | `1.21.4-1` | `all` | Python library for checking translation files | [yeager/l10n-lint](https://github.com/yeager/l10n-lint) |
| `python3-libvisio-ng` | `0.7.2-1` | `all` | Python parser for Microsoft Visio files | [yeager/libvisio-ng](https://github.com/yeager/libvisio-ng) |
| `python3-svlang` | `0.2.2-1` | `all` | Python library for Swedish language checks | [yeager/svlang](https://github.com/yeager/svlang) |
| `raknestod` | `0.1.0-1` | `all` | Visual math for children with IF | [yeager/raknestod](https://github.com/yeager/raknestod) |
| `readaloud` | `0.1.0-1` | `all` | Scan printed text and hear it read aloud | [yeager/ReadAloud](https://github.com/yeager/ReadAloud) |
| `regex-tester` | `0.1.5-1` | `all` | Visual regex tester with GTK4/Adwaita | [yeager/regex-tester](https://github.com/yeager/regex-tester) |
| `release-notes-editor` | `0.1.3` | `all` | GTK4 release notes editor with templates and translation support | [yeager/release-notes-editor](https://github.com/yeager/release-notes-editor) |
| `rhvoice-language-swedish` | `0.1.0-1` | `all` | Swedish language module for RHVoice | [yeager/rhvoice-swedish](https://github.com/yeager/rhvoice-swedish) |
| `rightsguide` | `0.1.0-1` | `all` | Guide to Swedish disability support and personal assistance | [yeager/RightsGuide](https://github.com/yeager/RightsGuide) |
| `rpm-policy-checker` | `0.1.0-1` | `all` | GTK4 RPM Policy Checker | [yeager/rpm-policy-checker](https://github.com/yeager/rpm-policy-checker) |
| `rutinkompis` | `0.3.6-1` | `all` | Step-by-step visual routine guides for children with autism | [yeager/rutinkompis](https://github.com/yeager/rutinkompis) |
| `safewalk` | `0.1.0-1` | `all` | Share GPS location during walks | [yeager/SafeWalk](https://github.com/yeager/SafeWalk) |
| `samtalsstod` | `0.1.0-1` | `all` | Visual conversation support cards for children with autism | [yeager/samtalsstod](https://github.com/yeager/samtalsstod) |
| `scummvm-gtk` | `0.2.3` | `all` | GTK4/Adwaita frontend for ScummVM | [yeager/scummvm-gtk](https://github.com/yeager/scummvm-gtk) |
| `sensorysafe` | `0.1.0-1` | `all` | Map places with high levels of noise, light or crowding | [yeager/SensorySafe](https://github.com/yeager/SensorySafe) |
| `signal-lantern` | `0.3.0-1` | `all` | GTK 4 system health helper for common Linux desktop problems | [yeager/signal-lantern](https://github.com/yeager/signal-lantern) |
| `signbridge` | `0.1.0-1` | `all` | Camera-based sign recognition and text display | [yeager/SignBridge](https://github.com/yeager/SignBridge) |
| `simplemail` | `0.1.0-1` | `all` | Email client with pictograms and text-to-speech | [yeager/SimpleMail](https://github.com/yeager/SimpleMail) |
| `skoldagen` | `1.0.0-1` | `all` | School Day Builder - Visual schedule builder | [yeager/skoldagen](https://github.com/yeager/skoldagen) |
| `sleepcoach` | `0.2.0-1` | `all` | Visual bedtime routines and sleep log | [yeager/SleepCoach](https://github.com/yeager/SleepCoach) |
| `snap-l10n` | `0.2.13-1` | `all` | View snap package translation status | [yeager/snap-l10n](https://github.com/yeager/snap-l10n) |
| `socialaberattelser` | `0.1.8-1` | `all` | Create and view social stories with images for autism | [yeager/socialaberattelser](https://github.com/yeager/socialaberattelser) |
| `speech-provider-piper` | `0.1.0-1` | `amd64` | Piper Speech Provider for GNOME Spiel | [yeager/speech-provider-piper](https://github.com/yeager/speech-provider-piper) |
| `stegvisaren` | `0.1.0-1` | `all` | Break down tasks into visual steps for children with ADHD/autism | [yeager/stegvisaren](https://github.com/yeager/stegvisaren) |
| `storymaker` | `0.2.0-1` | `all` | Create interactive stories with pictograms | [yeager/StoryMaker](https://github.com/yeager/StoryMaker) |
| `svlang` | `0.3.8-1` | `all` | Check Swedish spelling, grammar and style | [yeager/svlang](https://github.com/yeager/svlang) |
| `swedish-foss-terminology` | `20261229-1` | `all` | Swedish terminology for free and open source software | [yeager/swedish-foss-terminology](https://github.com/yeager/swedish-foss-terminology) |
| `swedish-tm` | `20261217-2` | `all` | English to Swedish translation memories for free software | [yeager/swedish-tm](https://github.com/yeager/swedish-tm) |
| `sysinfo-gtk` | `0.1.3` | `all` | GTK4/Adwaita system information and benchmark tool | [yeager/sysinfo-gtk](https://github.com/yeager/sysinfo-gtk) |
| `talrytmen` | `0.1.1-1` | `all` | Speech rhythm and prosody training for verbal dyspraxia | [yeager/talrytmen](https://github.com/yeager/talrytmen) |
| `taskbreaker` | `0.1.0-1` | `all` | Break tasks into small steps | [yeager/TaskBreaker](https://github.com/yeager/TaskBreaker) |
| `tidskollen` | `0.2.5-1` | `all` | Visual schedule timer for children with autism | [yeager/tidskollen](https://github.com/yeager/tidskollen) |
| `tm-manager` | `0.2.13-1` | `all` | Manage local Translation Memory files (TMX) | [yeager/tm-manager](https://github.com/yeager/tm-manager) |
| `tp-lint` | `1.8.4-2` | `all` | Lint PO files from the Translation Project | [yeager/tp-lint](https://github.com/yeager/tp-lint) |
| `tp-status` | `0.2.1-1` | `all` | Translation Project status viewer | [yeager/tp-status](https://github.com/yeager/tp-status) |
| `transitbuddy` | `0.1.0-1` | `all` | Plan public transport trips with step-by-step guidance | [yeager/TransitBuddy](https://github.com/yeager/TransitBuddy) |
| `transition-tracker` | `0.1.1` | `all` | GTK4 tool to track library transitions in Debian and Ubuntu | [yeager/transition-tracker](https://github.com/yeager/transition-tracker) |
| `tts-tester` | `0.2.4-1` | `all` | Text-to-speech engine comparison tool | [yeager/tts-tester](https://github.com/yeager/tts-tester) |
| `ubuntu-cloud-sync` | `0.4.2` | `all` | GTK setup and GNOME Files badges for cloud sync | [yeager/gnome-cloud-sync](https://github.com/yeager/gnome-cloud-sync) |
| `ubuntu-l10n` | `0.3.16-1` | `all` | Ubuntu/Launchpad translation statistics viewer | [yeager/ubuntu-l10n](https://github.com/yeager/ubuntu-l10n) |
| `ubuntu-start` | `0.3.58-1` | `all` | Ubuntu Desktop first-run and device troubleshooting guide | [yeager/ubuntu-start](https://github.com/yeager/ubuntu-start) |
| `valjaren` | `0.1.0-1` | `all` | Visual decision helper for children with autism/NPF | [yeager/valjaren](https://github.com/yeager/valjaren) |
| `vsdview` | `0.6.3-1` | `all` | GTK viewer for Microsoft Visio files | [yeager/vsdview](https://github.com/yeager/vsdview) |
| `waittimer` | `0.1.0-1` | `all` | Visual countdown timer for waiting | [yeager/WaitTimer](https://github.com/yeager/WaitTimer) |
| `wifi-analyzer` | `0.1.37` | `all` | GTK application for inspecting nearby Wi-Fi networks | [yeager/wifi-analyzer](https://github.com/yeager/wifi-analyzer) |
| `zigbee-manager` | `0.1.5-1` | `all` | Zigbee device management via Zigbee2MQTT | [yeager/zigbee-manager](https://github.com/yeager/zigbee-manager) |
| `zscaler-api-client` | `2.1.0` | `all` | Zscaler ZIA/ZPA API client | [yeager/zscaler-api-client](https://github.com/yeager/zscaler-api-client) |

<!-- package-list:end -->
