# Downloadstatistik und eigene automatische Downloads

Stand: 03.12.2026. Werkzeug: [`src/ecu_studio/tools/release_assets.py`](../src/ecu_studio/tools/release_assets.py).

## Kurzfassung

- Der Downloadzähler von GitHub erhöht sich bei **jedem** Abruf einer Release-Datei, egal ob ein Mensch, ein Crawler
  oder unsere eigene Testautomatisierung sie lädt. Er kennt weder Nutzer noch Installationen.
- Unsere Release- und Installer-Tests haben ältere Versionen bisher **in jedem Lauf und in jedem Job neu
  heruntergeladen**. Ein großer Teil der öffentlichen Zahlen stammt deshalb nachweislich von uns selbst.
- Ab jetzt lädt die Automatisierung jede veröffentlichte Datei höchstens **einmal pro Cache-Eintrag**. Der Schlüssel
  des Eintrags ist an die SHA-256 der Datei gebunden, und jede Wiederverwendung wird erneut geprüft. Jeder eigene
  Abruf und jeder Cache-Treffer wird protokolliert.
- Öffentlich genannt werden nur noch **Paketdownloads**, also `…-setup.exe` + `…-windows-x64.zip`. Sie sind
  ausdrücklich keine Nutzer- oder Installationszahl. Das Badge mit allen Downloads einschließlich der
  Prüfsummendateien wurde entfernt.
- Bestehende Releases bleiben unverändert: keine gelöschten oder neu hochgeladenen Dateien, keine zurückgesetzten
  Zähler, keine geänderten Tags.

## Ursachen der überhöhten Zahlen

| Quelle | Was geladen wurde | je Lauf |
|---|---|---|
| Installer-QA (`qa/**`), 13 Modi × 2 Windows-Runner | in 10 Modi je Runner die Vorversion (`v1.20.0`, `v1.20.1`, `v1.21.0-rc2`); `Update` zusätzlich die ZIP, jeweils mit `.sha256` | 20 Pakete + 20 Prüfsummendateien |
| Release-Workflow (Tag und `release-dry-run/**`), `update-test` auf 2 Runnern | ZIP und Setup der letzten stabilen Version, Setup mit `.sha256` | 4 Pakete + 2 Prüfsummendateien |
| Shields-Badge „Downloads“ | zeigte die Summe **aller** Dateien, also auch der Prüfsummendateien | – |

Bei 21 Installer-QA-Läufen und 30 Release-Läufen mit Downloads zwischen dem 21.10. und dem 03.12.2026 kommt so
schnell eine dreistellige Zahl zusammen.

## Zahlen (GitHub-Zähler, Stand 03.12.2026)

| | Anzahl |
|---|---:|
| Alle Dateien (bisheriges Badge) | 939 |
| davon Prüfsummendateien (`.sha256`) | 362 |
| **Paketdownloads** (Setup + ZIP) | **577** (Setup 368, ZIP 209) |
| davon **nachweislich eigene automatische Downloads** (Untergrenze, siehe unten) | **352** |

Pro Version (Paketdownloads laut GitHub / davon nachweislich eigene CI-Downloads):

| Release | Setup | ZIP | Paketdownloads | eigene CI-Downloads (Untergrenze) |
|---|---:|---:|---:|---:|
| v1.21.0 | 3 | 2 | 5 | 0 |
| v1.21.0-rc2 (Vorabversion) | 14 | 2 | 16 | 8 |
| v1.21.0-rc1 (Vorabversion) | 10 | 10 | 20 | 6 |
| v1.20.1 | 116 | 78 | 194 | 116 |
| v1.20.0 | 119 | 19 | 138 | 122 |
| v1.19.1 | 52 | 38 | 90 | 78 |
| v1.19.0 | 9 | 12 | 21 | 2 |
| v1.18.2 | 8 | 6 | 14 | 2 |
| v1.18.1 | 6 | 5 | 11 | 2 |
| v1.18.0 | 2 | 2 | 4 | 2 |
| v1.17.0 | 10 | 5 | 15 | 2 |
| v1.16.4 | 2 | 5 | 7 | 2 |
| v1.16.3 | 2 | 5 | 7 | 2 |
| v1.16.2 | 1 | 4 | 5 | 2 |
| v1.16.1 | 3 | 4 | 7 | 2 |
| v1.16.0 | 2 | 6 | 8 | 2 |
| v1.15.0 | 9 | 6 | 15 | 2 |
| **Summe** | **368** | **209** | **577** | **352** |

Die aktuelle Tabelle erzeugt `python -m ecu_studio.tools.release_assets stats`. Das Werkzeug liest nur die
Release-Metadaten der API, und das zählt nicht als Download.

### Wie die eigenen Downloads ermittelt wurden

Grundlage sind die Protokolle aller 60 noch abrufbaren Läufe von Release-Workflow und Installer-QA
(21.10.–03.12.2026). Gezählt wurde je Job und Datei genau eine Meldung, die einen erfolgreichen Abruf belegt:

- Installer-QA: `Download <Version> geprüft: <Datei>`, also die Datei und ihre `.sha256`;
- Release-Workflow: `Installiert: <Version> -> Update auf …` für die ZIP und `Installiert: <Version>` für Setup
  und `.sha256`.

Das Ergebnis ist eine **Untergrenze**. Abrufe in Jobs, die vor dieser Meldung abbrachen, Läufe ohne verfügbares
Protokoll und manuelle Abrufe von Entwicklern sind nicht enthalten. Für `v1.21.0` sind zwei manuelle Prüfabrufe
nach der Veröffentlichung bekannt (je einmal Setup und ZIP). Eine bereinigte Schätzung „echter“ Downloads wird
hier bewusst **nicht** veröffentlicht. Falls sie später erscheint, ist sie ausdrücklich als Schätzung gekennzeichnet.

Bei den Prüfsummendateien von `v1.19.1` übersteigen die rekonstruierten eigenen Abrufe (48) den öffentlichen
Zähler (37). Der Zähler von GitHub ist also nicht in jedem Fall vollständig. Für die Paketdateien liegt die
eigene Zahl bei jeder Datei unter dem öffentlichen Wert.

## Neue Regeln für die Automatisierung

1. **Kein Abruf ohne Bedarf.** Workflows verwenden `release_assets fetch` statt `gh release download`. Ein Test
   verhindert, dass `gh release download` oder `browser_download_url` wieder in einem Workflow auftauchen.
2. **Einmal pro Lauf.** Ein eigener Job lädt die benötigten Vorversionen einmal (`previous-release` im
   Release-Workflow, `previous-releases` in der Installer-QA) und gibt sie als Artefakt an alle Testjobs weiter.
   Die Testjobs dürfen nichts herunterladen (`--offline`). Fehlt eine gültige Kopie, schlägt der Job fehl.
3. **Cache mit gebundenem Schlüssel.** `release-assets-v1-<tag>-<16 Hex>`: Der Hash wird aus Dateinamen und den
   SHA-256-Digests gebildet, die GitHub beim Hochladen berechnet. Andere Bytes ergeben einen anderen Schlüssel.
   Eine neue Version hat ebenfalls einen anderen Schlüssel.
4. **Prüfung bei jeder Wiederverwendung.** Größe und SHA-256 jeder Kopie werden gegen den GitHub-Digest geprüft,
   jedes Paket zusätzlich gegen seine veröffentlichte `.sha256`. Eine beschädigte oder fremde Kopie wird verworfen
   und, wo das erlaubt ist, einmal neu geladen. Downloads landen erst in einer temporären Datei und werden nur nach
   bestandener Prüfung übernommen. Parallele Jobs auf derselben Maschine teilen sich die Kopie über eine Sperre.
5. **Cache-Pflege auf `main`** (`release-asset-cache.yml`, alle 6 Tage und manuell): Der Workflow hält die letzte
   stabile Version und die Vorversionen der Installer-QA im Cache des Standardzweigs. Tags und `qa/**`-Zweige
   dürfen von dort lesen. Ein Lauf mit Treffer lädt nichts, und jeder Zugriff verhindert die Verdrängung nach
   7 Tagen.
6. **Protokoll statt Telemetrie.** Jeder eigene Abruf, Treffer, verworfene Eintrag und Fehlschlag wird als
   JSON-Zeile festgehalten: Zeit, Repository, Version, Datei, Art, Ereignis, Bytes, Workflow, Job, Lauf und Zweck.
   Die Zusammenfassung steht im Job-Summary, die Protokolle bleiben 90 Tage als Artefakte `ledger-*` erhalten. Es
   werden keine Daten von Nutzern erfasst, und das Programm selbst sendet nichts.

### Sicherheitsgrenzen

- Keiner dieser Workflows läuft bei `pull_request`. Caches aus Pull Requests sind bei GitHub ohnehin auf den PR
  beschränkt und können keinen Eintrag von `main` oder eines Tags ersetzen.
- Für Abruf und Prüfung reichen Leserechte (`contents: read`). Schreibrechte hat nur der Veröffentlichungsjob, und
  der verwendet keinen Cache.
- Eine Kopie aus Cache oder Artefakt gilt erst nach der erneuten Prüfung gegen GitHubs Digest als gültig. Ein
  manipulierter Cache führt deshalb zu einem Fehlschlag oder einem neuen Abruf, nie zu einer ungeprüften Datei.
- Unverändert bleiben alle bisherigen Prüfungen: Firmware-Schutz, Versionsprüfungen, Installer-, Update-,
  Rollback- und Deinstallationstests, Release-Guard, Herkunftsnachweise und der Vergleich aller anderen Releases
  vor und nach der Veröffentlichung.

## Vier Arten von Prüfungen

| Art | Was | Download? |
|---|---|---|
| Prüfung des lokalen Builds | Build, Tests, Versionsangaben, Installer- und Update-Tests mit dem frisch gebauten Paket | nein |
| Prüfung der veröffentlichten Dateien | `release_assets verify-published`: Name, Größe und SHA-256 jeder veröffentlichten Datei gegen den Build (GitHub-Digest). Dazu `gh attestation verify` und der Release-Guard. | nein |
| Reales Update-Angebot | `release_assets offer`: Die Update-Logik der vorherigen stabilen Version (Quelltext ihres Tags) fragt die echte API ab. Sie muss die neue Version anbieten, und die angebotenen Digests müssen dem Build entsprechen. Ein Release Candidate darf auf dem stabilen Kanal nicht angeboten werden. | nein |
| Notwendige Downloads | Vorversionen für Update- und Installer-Tests (Installation von Setup/ZIP auf frischen Runnern) | höchstens einmal je Cache-Eintrag |

Mindestens eine echte Prüfung der veröffentlichten Dateien bleibt damit in jedem Release erhalten: der Vergleich
der von GitHub über die gespeicherten Bytes berechneten SHA-256 mit dem Build, der Herkunftsnachweis und das reale
Update-Angebot. Wer die Dateien selbst prüfen will, kann sie wie bisher mit der `.sha256` vergleichen. Das ist in
[CHECKSUMMEN.md](CHECKSUMMEN.md) beschrieben.

## Ersparnis

| Lauf | vorher | nachher, ohne Cache-Treffer | nachher, mit Treffer |
|---|---|---|---|
| Installer-QA | 20 Pakete + 20 Prüfsummendateien | 4 Pakete + 4 Prüfsummendateien | 0 |
| Release-Workflow | 4 Pakete + 2 Prüfsummendateien | 2 Pakete + 2 Prüfsummendateien¹ | 0 |

¹ Neu wird auch die `.sha256` der ZIP geprüft, die vorher ungeprüft geladen wurde.

### Gemessen am 06.12.2026 (Zweige `qa/download-hygiene` und `release-dry-run/download-hygiene`)

| Lauf | Downloads laut Protokoll | Cache-Treffer | Änderung der GitHub-Zähler | früher für denselben Lauf |
|---|---:|---:|---:|---:|
| Installer-QA, 26 Jobs, 1460 von 1460 Prüfungen bestanden | 8 (4 Pakete + 4 Prüfsummendateien) | 40 | +8 | 40 |
| Release-Dry-Run, 1. Lauf (leerer Cache) | 4 (2 Pakete + 2 Prüfsummendateien) | 4 | +4 | 6 |
| Release-Dry-Run, 2. Lauf (Cache des Zweigs) | 0 | 4 | 0 | 6 |

Die Zähler aller 68 Release-Dateien wurden vor und nach den Läufen über die API abgefragt. Sie haben sich genau um
die protokollierten Downloads erhöht, und keine andere Datei hat sich verändert. Die zusätzlichen 18 Prüfungen der
Installer-QA (vorher 1442) sind die Cache-Prüfungen, eine je Abruf einer Vorversion. Der Job, der die Vorversionen
holt, braucht 16–23 s und läuft parallel zum Build. An der Gesamtlaufzeit ist kein Unterschied über die übliche
Streuung der Runner hinaus erkennbar.

Der Dry-Run endet erwartungsgemäß im Job `publish-plan` mit „Release v1.21.0 existiert bereits – veröffentlichte
Dateien werden nie ersetzt“, denn diese Version ist schon veröffentlicht. Der Test auf einem Windows-Runner deckte
zudem einen Wettlauf in der Dateisperre auf: Ein gerade gelöschtes `.lock` meldet unter Windows „Zugriff
verweigert“. Das gilt jetzt als „belegt“, ein Regressionstest deckt den Fall ab.

## Grenzen

- Der Zähler von GitHub lässt sich weder filtern noch korrigieren. Die bisherigen Zahlen bleiben, wie sie sind.
- Die eigenen Downloads vor dieser Änderung sind nur als Untergrenze aus den noch vorhandenen Protokollen
  rekonstruierbar.
- Manuelle Abrufe, etwa zur Prüfung einer Veröffentlichung, erhöhen den Zähler weiterhin. Sie sollten über die API
  (Digest) statt über einen Download erfolgen.
- Die Cache-Pflege wirkt erst, wenn `release-asset-cache.yml` auf `main` liegt. Bis dahin lädt jeder neue Tag und
  jeder neue `qa/**`-Zweig die Vorversionen einmal. GitHub verdrängt Cache-Einträge nach 7 Tagen ohne Zugriff
  oder bei mehr als 10 GB pro Repository.
- Das Testgerüst der Installer-QA liegt nur auf `qa/**`-Zweigen. Neue QA-Zweige müssen vom Stand mit
  `-ReleaseCache` ausgehen (erstmals `qa/download-hygiene`).
- Downloads echter Nutzer durch den Updater des Programms sind echte Downloads und bleiben unverändert.
