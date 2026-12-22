<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/hero-de-dark.png">
  <img alt="ECU Studio AI – Intelligent ECU Calibration. Engineered for Precision." src="docs/brand/hero-de-light.png" width="100%">
</picture>

[English](README.md) &nbsp;·&nbsp; **Deutsch**

<br>

**[Für Windows herunterladen ›](https://github.com/PCTestAdmin/ECU-Studio-AI/releases/latest)** &nbsp;&nbsp;&nbsp;
[Neu in 1.21.0 ›](docs/RELEASE_NOTES_1.21.0.md) &nbsp;&nbsp;&nbsp;
[Unterstützte Steuergeräte ›](docs/ECU_SUPPORT_MATRIX.md)

<sub>Version 1.21.0 &nbsp;·&nbsp; Windows 10 und 11 &nbsp;·&nbsp; Installer oder portable ZIP, kein Python nötig &nbsp;·&nbsp; Deutsch und Englisch &nbsp;·&nbsp; GPL-3.0</sub>

**100 % kostenlos und Open Source.** Für Download und Nutzung brauchst du weder Passwort noch Lizenzschlüssel,
kostenpflichtige Aktivierung oder Abonnement. Die GitHub-Anmeldung ist freiwillig und nur für Community-Funktionen vorgesehen.

[Offizielle Downloads](https://github.com/PCTestAdmin/ECU-Studio-AI/releases) · [Vorschau auf 1.22](docs/PREVIEW_1.22.de.md) · [Roadmap](ROADMAP.md)

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/screens/de-dark-workspace.png">
  <img alt="Arbeitsbereich von ECU Studio AI: Kennfeldkatalog mit dem Beleg zu jedem Fund und Heatmap eines erkannten 16 × 16-Kennfelds" src="docs/brand/screens/de-light-workspace.png" width="100%">
</picture>

<sub>Das echte Programm, aufgenommen mit einer synthetischen Demo-Datei. Keine Herstellerdaten.</sub>

</div>

<br>

<div align="center">

## Findet Kennfelder. Auch ohne Definition.

ECU Studio AI liest den Programmcode des Steuergeräts, findet Kennfelder, Kennlinien und ihre Achsen und sagt dir<br>
bei jedem einzelnen Fund, **welcher Beleg dahintersteht**: Programmcode, Datensatz oder nur ein Datenmuster.

</div>

<br>

<table>
<tr>
<td width="33%" valign="top">

### Finden
Kennfelder, Kennlinien und Achsen in unbekannten BIN-Dateien: aus den Adressen, die der Programmcode selbst lädt,
aus Datensätzen mit Anzahl und Achsen und aus der Struktur der Daten.

</td>
<td width="33%" valign="top">

### Belegen
Jeder Fund nennt seine Beweisart: *Code-Beleg*, *Strukturbeleg* oder *Datenmuster-Vermutung*. Keine erfundenen
Prozentzahlen. Kein Fund gibt sich als mehr aus, als er ist.

</td>
<td width="33%" valign="top">

### Schützen
Die Originaldatei wird nie verändert. Änderungen liegen als nachvollziehbare Ebene darüber, geprüft durch die
zentrale Schreibprüfung, den Flash-Preflight, den Zwillings-Check und belegte Checksummen.

</td>
</tr>
</table>

<br>

## Beweis statt Bauchgefühl

ECU Studio AI beginnt mit einer Frage: **Wo greift der Programmcode auf Daten zu, und mit welchen Achsen?** Jeder
Fund wird nach seiner stärksten Beweisart eingestuft. Die App zeigt die Art des Belegs, nie eine Wahrscheinlichkeit.

| Belegstufe | Was dahintersteht | Was gefunden wird |
|---|---|---|
| **Code-Beleg** | der Programmcode adressiert die Tabelle, mit oder ohne Achsen | Verweise aus C16x-, TriCore-, 68k-, SH-2-, HC11- und 8051-Code; TriCore-Aufrufe sind experimentell |
| **Strukturbeleg** | Kopf-Datensatz, Achse aus Datensatz, Achsen-Array | `nx, ny, X-Achse, Y-Achse, Werte` bzw. Anzahl mit steigenden Stützstellen |
| **Datenmuster-Vermutung** | nur Zeilenabstand bzw. Raster | glatte Fläche ohne weiteren Beleg, in der Prüfliste als eigene, einklappbare Gruppe |

<sub>Alle Funde sind Geometrie-Hypothesen: Start, Größe, Datentyp und Achsen. Name, Einheit und Funktion kommen nur
aus einer passenden Definition oder deiner eigenen Prüfung, nie aus einer Vermutung. Die Stufe ist keine
Wahrscheinlichkeit und nicht unabhängig validiert.</sub>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/architecture-de-dark.svg">
  <img alt="Wie eine Datei durch ECU Studio AI läuft: laden, identifizieren, Belege sammeln, prüfen, absichern. Alles läuft lokal." src="docs/brand/architecture-de-light.svg" width="100%">
</picture>

<br>

## Lokale KI, die Regeln entscheiden

Alles läuft auf deinem PC, und das Programm arbeitet vollständig offline. Firmware, Definitionen und Projekte
verlassen deinen Rechner nicht; es gibt keinen Cloud-Dienst, kein Konto und keine Telemetrie. Das Netz wird nur auf
deinen Wunsch genutzt: für die Update-Prüfung (die automatische Prüfung ist ab Werk aus) und, auf Anfrage, für eine
öffentliche Open-Source-Definition mit festgelegtem Hash. Hochgeladen wird nie etwas.

Die Erkennung ist **zuerst regelbasiert**. Zwei kleine lokale Modelle, als einfache JSON-Dateien mitgeliefert und auf
deinem PC ausgewertet, helfen nur dabei, die Funde der Regeln sinnvoll zu ordnen:

| Teil | Was er tut | Trainiert auf | Was er nie tut |
|---|---|---|---|
| **Regelbasierte Erkennung** | findet Code-Verweise, Datensätze mit Achsen und Datenmuster und vergibt die Belegstufe | – (feste Regeln) | – |
| **Strukturprüfung** | ergänzt einen ausdrücklich *ungeprüften* KI-Strukturwert und kann Strukturkandidaten geringfügig umsortieren | nur im Projekt synthetisch erzeugte Flächen | ein plausibles Kennfeld entfernen, ein Kennfeld benennen oder seine Belegstufe ändern |
| **Kalibrier-Ranker** | reiht Strukturvorschläge nach ihrer Geometrie | offene Kalibriervorgaben aus rusEFI (GPL-3.0, Quellen beiliegend) | ein Kennfeld, eine Steuergerätefamilie oder eine Abstimmung bestätigen |

Keines der Modelle wurde an zurückgehaltener Hersteller-Firmware geprüft, und für ihr Training wurden keine privaten
Firmware- oder Referenzdaten verwendet ([Modellkarte](docs/MODELLKARTE.md)). Ein KI-Vorschlag gibt nie einen
Schreibvorgang frei: Jede Änderung läuft weiter durch die zentrale Schreibprüfung und deine eigene Prüfung.

**Funktionshypothesen sind optional und ab Werk aus.** Sie schlagen je Tabelle einen Funktionsnamen aus ihren
Beziehungen zu anderen Tabellen vor, brauchen Anker aus einer Definition und sind deutlich als experimentell
gekennzeichnet. Einschalten unter *Werkzeuge → Funktionshypothesen anzeigen (experimentell)*.

<br>

## Smart Map Transfer

Übertrage deine Änderungen von einem Softwarestand auf einen Schwesterstand, Zelle für Zelle und unter deiner
Kontrolle.

- **Änderungen statt Adressen:** Übertragen wird die physikalische Änderung jeder Zelle (ORI → MOD des
  Quellprojekts), nie eine blinde Kopie von Bytes an derselben Adresse.
- **Nur belegte Paare:** Übertragbar ist ein Kennfeld nur, wenn Quell- und Zieldefinition bestätigt sind und die
  Achsen passen. Dateien, die keine Schwesterstände sind, werden mit Begründung abgelehnt.
- **Vorschau vor der Freigabe:** jede Zelle mit altem und neuem Wert. Interpolation auf andere Achsen nur auf
  Wunsch, mit Prüfung von Einheit und Wertebereich.
- **Umkehrbar:** Die Übertragung ist ein rückgängig machbarer Schritt im Projektverlauf. Sie ist nie eine
  Flashfreigabe.

Zu finden unter *Werkzeuge → AI Smart Map Transfer …*. Liegen die Kennfelder in den Ständen an anderen Stellen,
paart *Werkzeuge → Softwarestände: Kennfelder mathematisch abgleichen …* sie zuerst.

<br>

## Genauer hingesehen

<table>
<tr>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/screens/de-dark-3d.png">
  <img alt="3D-Ansicht eines erkannten Kennfelds" src="docs/brand/screens/de-light-3d.png" width="100%">
</picture>
<p align="center"><b>3D-Ansicht</b><br><sub>Die Form eines Kennfelds sofort erfassen, mit echten Achsen oder Indexabstand.</sub></p>
</td>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/screens/de-dark-support.png">
  <img alt="Unterstützte Steuergeräte in der App, mit dem gemessenen Stand jeder Familie" src="docs/brand/screens/de-light-support.png" width="100%">
</picture>
<p align="center"><b>Unterstützte Steuergeräte</b><br><sub>Jede Familie mit ihrem gemessenen Stand, direkt in der App.</sub></p>
</td>
</tr>
</table>

<details>
<summary><b>Mehr: 2D-Bearbeitung, Hex-Editor und Smart Map Transfer</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/screens/de-dark-edit.png">
  <img alt="2D-Bearbeitung: ein Zellblock über den geprüften Schreibweg angehoben, geändertes Kennfeld im Katalog markiert" src="docs/brand/screens/de-light-edit.png" width="100%">
</picture>
<p align="center"><b>2D-Bearbeitung</b><br><sub>Zellen oder ganze Blöcke im eigenen Tab des Kennfelds bearbeiten; jeder Schreibvorgang läuft durch die zentrale Schreibprüfung und ist rückgängig machbar.</sub></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/screens/de-dark-hex.png">
  <img alt="Hex-Editor mit hervorgehobenen geänderten Bytes" src="docs/brand/screens/de-light-hex.png" width="100%">
</picture>
<p align="center"><b>Hex-Editor</b><br><sub>Jedes geänderte Byte hervorgehoben, gegenüber dem unveränderten Original.</sub></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/screens/de-dark-transfer.png">
  <img alt="Smart Map Transfer: Vorschau jeder Zelle vor der Freigabe der Übertragung" src="docs/brand/screens/de-light-transfer.png" width="100%">
</picture>
<p align="center"><b>Smart Map Transfer</b><br><sub>Quelle ORI und MOD, Ziel vorher und nachher, Zelle für Zelle, bevor du freigibst.</sub></p>

</details>

<details>
<summary><b>Mehr: kurze Clips des Programms in Aktion</b></summary>
<br>

| Kennfeldsuche | ORI/MOD-Vergleich | Filter nach Belegstufe |
|:---:|:---:|:---:|
| <img src="docs/clips/scan.gif" width="280" alt="Kennfeldsuche mit einem Klick"> | <img src="docs/clips/compare.gif" width="280" alt="ORI/MOD-Vergleich"> | <img src="docs/clips/filter.gif" width="280" alt="Filter nach Belegstufe"> |
| **Softwarestand-Vergleich** | **Kennfeldpaket** | **XDF-Export** |
| <img src="docs/clips/versions.gif" width="280" alt="Softwarestand-Vergleich"> | <img src="docs/clips/mappack.gif" width="280" alt="Kennfeldpaket"> | <img src="docs/clips/xdfexport.gif" width="280" alt="XDF-Export"> |

<sub>Aufgenommen mit synthetischen Demo-Dateien aus <a href="examples/README.md"><code>examples/demo</code></a>.</sub>

</details>

<br>

## Gemessen, nicht versprochen

Die Herstellerdefinition dient **nur als Referenz**, nie als Eingabe. Die Werte unten sind die von 1.21.0, gemessen
am Release-Stand und identisch mit 1.21.0-rc2.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/recall-de-dark.svg">
  <img alt="Exakt gefundene 2D-Kennfelder von ECU Studio AI 1.21.0 je Steuergerätelinie, Kalibrierbereich und Vollflash" src="docs/brand/recall-de-light.svg" width="100%">
</picture>

| Daten | Abbilder | verifizierbare 2D-Kennfelder | exakt gefunden | Datentyp richtig (unter exakten) |
|---|---:|---:|---:|---:|
| Entwicklungsdaten | 58 | 52 508 | 35 276 (67,2 %) | 96,2 % |
| Historischer Holdout, nur Regressionsprüfung | 105 | 91 370 | 56 688 (62,0 %) | 93,1 % |

> [!IMPORTANT]
> Alle Werte stammen aus den **privaten Referenzdaten eines Datengebers** und sind **nicht unabhängig validiert**.
> Der Holdout dient seit seiner ersten Messung nur noch als Regressionsprüfung. Die Zahlen sind keine Zusage zur
> Erkennungsgenauigkeit, und ein erkanntes Kennfeld ist nie eine Flashfreigabe. Alle Tabellen, Verfahren und
> Grenzen: [docs/STABLE_1.21.0.md](docs/STABLE_1.21.0.md#41-ergebnisse-der-erkennungsprüfung-benchmarks) ·
> Verlauf je Version: [docs/PROGRESS.md](docs/PROGRESS.md).

Synthetische Negativkontrollen (Zufallsdaten, gelöschter Flash, leer, komprimiert, Wiederholungen, Programmcode,
falsche Familie) ergeben keinen Fund; eine Datei aus reinen Rampen ergibt einen.

<br>

## Steuergeräte

Stand der [Support-Matrix](docs/ECU_SUPPORT_MATRIX.md), geprüft für **1.21.0**. Eine aufgeführte Familie heißt
**nicht**, dass ihre Kennfelder zuverlässig erkannt werden.

**Entwicklungsdaten** wurden bei der Entwicklung der Erkennungsregeln verwendet. Der **historische Holdout** wurde
dabei zurückgehalten und dient seit seiner ersten Messung nur noch als Regressionsprüfung. Beide stammen aus den
privaten Referenzen eines Datengebers; veröffentlicht werden nur Zählwerte.

| Daten | Familien | Exakt erkannte 2D-Kennfelder (1.21.0) |
|---|---|---|
| **Entwicklungsdaten** | Bosch MEVD17.2 (BMW N55) · TriCore | Vollflash 8 545 / 9 894 · Kalibrierbereich 4 837 / 9 894 |
| | Siemens MSD80 (BMW N53/N54) · TriCore | Vollflash 14 803 / 15 613 · Kalibrierbereich 7 091 / 17 107 |
| | Siemens MS43 · C167 | 197 / 367, Präzision 78 % (öffentliche Community-XDF) |
| **Historischer Holdout** (nur Regressionsprüfung) | Bosch MEVD17.2.3 (BMW B38/B48) · TriCore | Vollflash 17 356 / 23 511 · Kalibrierbereich 11 874 / 23 511 |
| | Siemens MSD80 (BMW N43) · TriCore | Vollflash 8 761 / 9 009 · Kalibrierbereich 4 401 / 10 253 |
| | Siemens MSV90 (BMW N52) · TriCore | Vollflash 9 727 / 10 722 · Kalibrierbereich 4 156 / 13 340 |
| | Bosch ME9 (BMW N40) · PowerPC | Kalibrierbereich 413 / 1 024 |
| **Regression** | Siemens MS42 · C167 | 22 / 213, Präzision 71 %; Erkennung gering |
| **In früheren Versionen gemessen** | Bosch EDC17CP09, EDC16C31/C35, ME9.2.1, MED9.1, MED17.1.62, ME7/ME7.5, M4.4 · Siemens MSD85, MS45 · BMW MSS54 · Denso SH-2 (Subaru) · GM P01 · Hyundai/Kia SIM2K · Speeduino | gemessen am 21.10.2026 (1.15/1.16); Referenzpaare liegen nicht mehr vor, nicht wiederholt |
| **Nur Identifikation** | weitere Bosch EDC17, EDC16C34, MED17.5/17.7, MEVD17.4.6, MG1, MD1 · Continental Simos, SID · Siemens MSD81/MSV70/MSV80 | Familie aus Kennungen benennbar; Erkennung **nicht gemessen** |
| **Nicht getestet** | Delco Multec S („D98…“) · Siemens MSS60 | keine rechtlich nutzbaren Referenzpaare |

<sub>Nichts davon ist unabhängig validiert. In der App: <b>Hilfe → Unterstützte Steuergeräte …</b></sub>

> Du hast ein Original mit passender, rechtmäßig nutzbarer Definition? Genau solche Messungen bringen das Projekt
> weiter, siehe [CONTRIBUTING.md](CONTRIBUTING.md). Bitte **keine Original-Firmware hochladen**.

<br>

## Alles in einer Workbench

<table>
<tr>
<td width="33%" valign="top">

**Erkennen**
- Kennfelder ohne Definition über Programmcode-Verweise, Datensätze mit Achsen und Datenmuster
- Achsen erkannt, zugeordnet und als gemeinsame Achsgruppen dargestellt
- Belegstufe je Fund
- Dubletten und Überwachungskopien markiert
- Softwarestand-Vergleich mit Namensübertragung
- Smart Map Transfer zwischen Schwesterständen, mit Zellvorschau
- Funktionsgraph (experimentell, öffnet nur auf Aufruf), Funktionshypothesen (experimentell, ab Werk aus) und Signal-Tracing

</td>
<td width="33%" valign="top">

**Prüfen**
- Flash-Preflight für jede geänderte Byteposition
- Zwillingskennfelder auf gleiche Änderung geprüft
- Checksummen und Integrität: fünf klare Status, Korrektur nur mit am Original belegtem Verfahren, mit Byte-Vorschau und Nachprüfung ([Details](docs/CHECKSUMMEN.md))
- Software-Kennung (EPK) gegen die Definition

</td>
<td width="33%" valign="top">

**Bearbeiten**
- Definitionen: XDF, A2L/DAMOS, RomRaider, CSV, HEX/S19, [Kennfeldpakete](docs/MAP_PACK.md)
- Ansichten: Tabelle, Heatmap, 2D, 3D, Hex-Editor, Speicheratlas
- ORI/MOD-Vergleich zellgenau
- Definition bearbeiten mit Vorschau, XDF-Export mit Rückimport-Prüfung
- Undo/Redo, Projektstände, Batch mit Vorschau

</td>
</tr>
</table>

<br>

## ECU Studio AI holen

| | Installer | Portabel |
|---|---|---|
| **Datei** | `ECU-Studio-AI-<Version>-setup.exe` | `ECU-Studio-AI-<Version>-windows-x64.zip` |
| **Einrichten** | ohne Administratorrechte | entpacken und `ECU-Studio-AI.exe` starten |
| **Updates** | aus der App, mit Prüfsumme, Selbsttest und Rollback | ebenso |

**[Neueste Version holen ›](https://github.com/PCTestAdmin/ECU-Studio-AI/releases/latest)** &nbsp;
Danach **Datei → BIN öffnen …**. Zum Ausprobieren liegt unter [`examples/demo`](examples/README.md) eine synthetische
Demo-Datei. Die Sprache steht unter *Einstellungen → Sprache / Language*; ab Werk folgt sie der Systemsprache.

<details>
<summary><b>Windows meldet „Der Computer wurde durch Windows geschützt“?</b></summary>
<br>

ECU Studio AI ist noch **nicht code-signiert**, deshalb warnt Windows SmartScreen beim ersten Start. Im Fenster
**Weitere Informationen → Trotzdem ausführen** wählen, oder vor dem Entpacken: Rechtsklick auf die ZIP →
**Eigenschaften** → **Zulassen** anhaken → OK.

Echtheit prüfen: Die SHA-256 der Datei (`Get-FileHash <datei>`) muss mit der `.sha256`-Datei des Releases
übereinstimmen; die Build-Herkunft belegt `gh attestation verify <datei> --repo PCTestAdmin/ECU-Studio-AI`.
</details>

<details>
<summary><b>Wie funktionieren die Updates?</b></summary>
<br>

| Schritt | Was passiert |
|---|---|
| Prüfen | Nur wenn du es willst: **Einstellungen → Jetzt nach Updates suchen**, oder beim Start und höchstens einmal täglich, sobald du **Automatisch nach Updates suchen** einschaltest (ab Werk aus). Abgefragt wird nur die GitHub-Releases-API, nur nach **stabilen** Versionen; es wird nichts hochgeladen. Ohne Internet passiert nichts. Vorabversionen werden nur nach dem Einschalten des Testkanals angeboten. |
| Fragen | Version und Änderungen: **Jetzt aktualisieren** · **Später erinnern** · **Diese Version überspringen**. |
| Holen | Nur aus den Releases dieses Repositorys; die SHA-256 muss mit der veröffentlichten Prüfsumme **und** GitHubs eigener Angabe übereinstimmen. |
| Installieren | Nach dem Schließen (ungespeicherte Arbeit wird abgefragt) durch einen separaten Updater: jede Datei geprüft, eigene Dateien übernommen, alte Version gesichert. |
| Absichern | Selbsttest der neuen Version, bei einem Fehler automatisch zurück zur alten. **Einstellungen → Vorherige Version wiederherstellen …** holt sie jederzeit zurück. |

Projekte und Einstellungen liegen außerhalb des Programmordners und bleiben unberührt. Ungespeicherte Arbeit sichert
das Programm alle zwei Minuten als Wiederherstellungsprojekt in `%USERPROFILE%\.ecu_studio_ai\recovery`. Vor jeder
Veröffentlichung wird genau dieser Weg automatisch auf frischen Rechnern mit Windows Server 2022 und 2025
durchgespielt.
</details>

<br>

## Sicherheit und Grenzen

> [!WARNING]
> **ECU Studio AI gibt keine Flashfreigabe.** Checksummen werden nur mit einem am Original belegten Verfahren oder
> einem geprüften Profil verifiziert und korrigiert; Signaturen und weitere Prüfungen des Steuergeräts bleiben
> ungeprüft. Geänderte Dateien vor dem Flashen mit einem geeigneten Werkzeug prüfen. Eingriffe können
> Typgenehmigung, Abgasverhalten und Versicherungsschutz betreffen.

| Was ECU Studio AI tut | Was es bewusst **nicht** tut |
|---|---|
| das Original unverändert lassen, Änderungen als nachvollziehbare Ebene | automatisches „Stage 1“-Tuning |
| jeden Fund mit seiner Art des Belegs zeigen | Abgas- oder Schutzfunktionen abschalten |
| Checksummen nur mit belegtem Verfahren korrigieren, mit Vorschau, Nachprüfung und Protokoll | Flashfreigaben erteilen, Signaturen umgehen |
| Firmware lokal halten; sie wird nie hochgeladen | Kennfeldnamen erfinden |

Keine Firmware im Repository: Tests verhindern Programmdateien, Archive und Firmware außerhalb von `examples/`.
Mitgelieferte MS4x-XDFs (MS4x Dev Team) und rusEFI-Presets stehen unter GPL-3.0, Herkunft in den `NOTICE.txt` unter
`src/ecu_studio/recognition/data/`. Sicherheitslücken bitte vertraulich melden: [SECURITY.md](SECURITY.md).

<br>

## Für Entwickler

```bat
start_windows.bat          :: Umgebung anlegen und Oberfläche starten (Python 3.10–3.13)
python -m pytest -q        :: alle Tests
build_exe_windows.bat      :: Windows-Paket bauen (ZIP + Installer, mit Tests)
```

[Dokumentation](docs/README.md) · [Release-Ablauf](docs/RELEASE.md) · [Beispiele](examples/README.md) ·
[Changelog](CHANGELOG.md) · [Mitmachen](CONTRIBUTING.md) · [Roadmap](ROADMAP.md)

## Vorschau auf 1.22 · noch nicht veröffentlicht

Die stabile Version 1.21.0 bietet Deutsch und Englisch. Im Entwicklungsstand gibt es eine russische Oberfläche.
Die Übersetzung wurde maschinell vorbereitet und teilweise überarbeitet. Die fachsprachliche Prüfung steht noch aus.

Im Community Center kannst du einen Entwurf lokal bearbeiten und die vollständige JSON-Vorschau prüfen.
Die Anmeldung bei GitHub ist freiwillig. Eine als Issue veröffentlichte Meldung ist öffentlich sichtbar.

v113 bleibt das Standardmodell. Die experimentelle Lesart-Suche und der Tiefenscan sind standardmäßig aus.
In einer neuen synthetischen Testreihe blieb die Trefferzahl des Tiefenscans von dev3 zu dev4 gleich.
Die Kalibrierung verbesserte sich. Wie gut das auf realer Firmware funktioniert, bleibt offen.

[Community Center, Messergebnisse und Grenzen der Auswertung](docs/PREVIEW_1.22.de.md) · [Roadmap](ROADMAP.md)

<br>

<div align="center">
<sub>ECU Studio AI · <a href="LICENSE">GPL-3.0</a> · Kalibrierwerkzeug ohne Herstellerbezug, kein Ersatz für eine fachliche Prüfung</sub>
</div>
