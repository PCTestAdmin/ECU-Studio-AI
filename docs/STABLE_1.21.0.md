# Weg zu 1.21.0 stabil – Freigabekriterien, Entscheidungen und Prüfplan

Stand: 02.12.2026. Zweig `release/1.21.0` (Basis: veröffentlichte Vorabversion `v1.21.0-rc2`, Commit `0df29ee`).
Dieser Zweig nimmt **nur** Änderungen auf, die für die stabile Veröffentlichung nötig sind: belegte Fehler,
Kennzeichnung oder Abschaltung nicht ausreichend abgesicherter Funktionen, Release-Dokumente. Keine neuen
Funktionen, keine Architekturänderungen. Die Entwicklung von 1.22.0 (`feat/1.22-nextgen`) ist bis zur
Veröffentlichung von 1.21.0 stabil **pausiert**.

**1.21.0 stabil wird nur nach ausdrücklicher Freigabe veröffentlicht.**

## 1. Rückmeldungen seit rc2 (tatsächlich)

| Quelle | Stand 02.12.2026 |
|---|---|
| Externe GitHub-Issues | **0**. Die 29 Issues #31–#59 stammen aus der eigenen Prüfung des Projekts |
| GitHub Discussions | **0** Beiträge |
| Eingereichte Testberichte des Tester-Assistenten | **0** |
| Installer- oder Update-Probleme, Abstürze, Schreibkonflikte | keine gemeldet |
| Paketdownloads¹ `v1.21.0-rc2` (Setup / ZIP) | 3 / 2 |
| Paketdownloads¹ `v1.21.0-rc1` (Setup / ZIP) | 10 / 10 |
| Paketdownloads¹ `v1.20.1` (Setup / ZIP) | 93 / 67 |
| Zugriffe auf das Repository (14 Tage) | 486 Aufrufe, 171 verschiedene Besucher |

¹ GitHub-Downloadzähler, enthält die eigenen automatischen Test-Downloads (Release-Workflow und Installer-QA) und ist keine Zahl von Nutzern oder Installationen; siehe [DOWNLOAD_STATISTICS.md](DOWNLOAD_STATISTICS.md).

Es liegen **keine externen Rückmeldungen** vor. Daraus folgt weder „fehlerfrei“ noch „bewährt“, denn die Vorabversionen
hatten nur sehr wenige Nutzer. Der Inhaber hat entschieden, ohne weitere öffentliche Testphase freizugeben (§ 3, E3).
Die abschließende Prüfung (§ 4) ersetzt die Testphase nicht, sie ist aber die Grundlage der Freigabe.

## 2. Freigabekriterien

| Kriterium | Stand | Nachweis bzw. offene Arbeit |
|---|---|---|
| Keine bekannten kritischen Schreibschutzfehler | ✅ | zentrale Schreibprüfung, Zellbreite der Achsen (rc2), synthetische Tests aller Schreibwege ([Schreibsicherheit](EDIT_SAFETY_REVIEW.md)); keine Meldungen |
| Keine bekannten kritischen Absturz- oder Datenverlustprobleme | ✅ | eigene Prüfung nach rc2: Start mit beschädigten Daten (#42), Update/Wiederherstellung (#43, #44, #48), Selbsttest (#46), Analyse-Hänger (#47), Projekte öffnen (#45, #49), Versionsvergleich (#50, #52), Namensübertragung (#51); aus der abschließenden Prüfung Wiederherstellungsprojekte (#55), übergroße Originaldatei (#56), Achsrollen beim Smart Transfer (#57), Prüfstatus im Definitionseditor (#58), Fingerprint-Bibliothek mit zwei Fenstern (#59); alle behoben, je mit Regressionstest |
| Deutsche und englische Oberfläche | ✅ | Übersetzungsprüfung ohne Lücken; Unterstützungsübersicht vollständig englisch (#53, #54) |
| Vollständige Testsuite erfolgreich | Prüfung § 4 | auf dem unveränderten Release-Commit, lokal und im Release-Build, Python 3.11/3.12, CodeQL |
| Geprüfter Installer und Update-Kanal | Prüfung § 4 | Installer-QA auf frischen Windows-Server-2022/2025-Runnern, einschließlich Update von 1.20.1 und rc2, Abbruch und Rückkehr zur vorherigen Version |
| Bewertung und Kennzeichnung der ab Werk aktiven Erkennungsfunktionen | ✅ | § 3, Entscheidungen E1–E3 umgesetzt |
| Vollständige deutsche und englische Release Notes | ✅ | [RELEASE_NOTES_1.21.0.md](RELEASE_NOTES_1.21.0.md), CHANGELOG |
| Transparenter Signaturstatus | ✅ dokumentiert | nicht signiert (weder Authenticode noch Update-Signatur); Untersuchung § 5 |
| Unabhängige Validierung | ❌ nicht vorhanden | keine neuen rechtmäßig nutzbaren Referenzdaten; Umgang: § 3 |

## 3. Funktionen ab Werk und Entscheidungen

Grundsatz: Eine Funktion ist in der stabilen Version **ab Werk aktiv**, wenn sie veröffentlicht und an Daten gemessen
ist, oder wenn sie nur zusätzliche Vorsicht erzeugt (mehr „?“, mehr Rückfragen, keine Schreibfreigabe). Eine
Funktion, die **Aussagen** liefert, deren Fehlerrate nur an den Daten eines Datengebers gemessen ist und die Nutzer
irreführen kann, wird in der stabilen Version **abgeschaltet oder sichtbar als experimentell getrennt**.

| Funktion | rc2 ab Werk | Beleglage | 1.21.0 stabil |
|---|---|---|---|
| Mitgelieferte, geprüfte Definitionen | an | Identitätsprüfung je Datei | an |
| A2L/DAMOS, XDF, RomRaider, CSV | an | seit 1.15.0 veröffentlicht, Tests | an |
| Klassische Erkennung (C16x-Codeverweise, Datensätze, Achsen-Arrays, Datenmuster) mit Belegstufe | an | seit 1.15–1.19 veröffentlicht, historische Messungen | an |
| Erkennungsausbau 1.21.0-rc1 (TriCore-Verlagerung, Zeigertripel, gemischte Achsbreiten …) | an | Entwicklungsdaten und Holdout eines Datengebers | an; in den Notes als „an Daten eines Datengebers gemessen“ |
| TriCore-Codebelege aus rc2 (Kennlinienroutinen, nur im Code erkennbare Achsen, beide Achssuchen einer Routine) | an | nur TriCore-Linien eines Datengebers; Holdout nur Regression | **E2:** an, jeder darauf beruhende Fund beginnt in Beleg und Notiz mit „Experimentell (TriCore-Programmcode)“ |
| Datentyp mit Status und „?“ | an | erhöht nur Vorsicht | an |
| Zentrale Schreibprüfung, Zellbreite der Achsen | an | synthetische Tests aller Schreibwege | an (Sicherheitsfunktion) |
| Funktionshypothesen (Funktionsname je Tabelle über Beziehungen) | an (Prüfhilfe) | ohne Definition keine Namen; bei Funktionen, die in der Definition fehlen, nur falsche Namen | **E1: ab Werk aus**, einschaltbar unter *Werkzeuge → Funktionshypothesen anzeigen (experimentell)*; Achsprüfhilfen bleiben an |
| Funktionsgraph mit TriCore-Datenfluss | auf Aufruf | zwei Linien eines Datengebers | auf Aufruf, Titel mit „experimentell“ |
| 32-Bit-Rohsuche, TCU-Wortpaar-Kurven | aus (Opt-in, „experimentell“) | keine Validierung | aus |
| Zwei kleine Lernmodelle (nur Umsortierung) | an | geklärte Herkunft, entfernen nichts | an (dokumentiert) |
| Checksummen-Korrektur | nur bewiesene Algorithmen | 199/199 Herstellerwerte (Bosch-Multipoint) | unverändert |
| Tester-Assistent | auf Aufruf | lokal, kein Netzwerk | unverändert |
| Update-Suche | aus (Offline zuerst) | – | aus |

**Entscheidungen des Inhabers (02.12.2026):**

- **E1:** Funktionshypothesen ab Werk aus. Ein falscher, „stark gestützter“ Funktionsname ist die irreführendste
  Aussage der Vorabversion. Ohne unabhängige Validierung gehört sie nicht in den stabilen Standard.
- **E2:** Die TriCore-Codebelege bleiben an und werden je Fund gekennzeichnet. Sie entfernen Fehlfunde; der Holdout
  (nur Regression) zeigt keinen Verlust. Die Kennzeichnung ändert weder Geometrie noch Herkunft noch Prüfstatus und
  erteilt keine Schreibfreigabe.
- **E3:** Keine weitere öffentliche Testversion (kein rc3), keine weitere Testphase und keine 14-tägige Wartefrist.
  Freigegeben wird direkt als stabile Version, nach den abschließenden Prüfungen in § 4. Bis dahin ruht die
  Entwicklung von 1.22.0; ECU Map Core wird nicht eingebunden.

## 4. Abschließende Prüfung

Blocker sind nur belegte Fehler in Schreibsicherheit, Datenverlust, Absturz, Installer, Update und Oberfläche. Fehlende
Steuergerätefamilien und Gütewünsche sind keine Blocker. Geprüft wird auf dem **unveränderten Release-Commit**
(Version 1.21.0 gesetzt, keine Änderung danach):

1. Vollständige Testsuite lokal (isoliertes Profil) und im Release-Build; i18n-Prüfung; Support-Matrix `build --check`;
   Firmware-Schutz.
2. Erkennung gegen rc2 auf Entwicklungsdaten, Holdout (nur Regression), Regressionssatz und Negativbestand: Funde
   identisch, gewollte Änderung nur die Kennzeichnung (E2). Laufzeit und Speicher.
3. Release-Probelauf (`release-dry-run/1.21.0`): Build, Tests, Notes, Pakete, Update-Praxistest, ohne Veröffentlichung.
4. Installer-QA auf frischen Runnern (Windows Server 2022/2025): Neuinstallation, Update aus der Anwendung von 1.20.1
   und von rc2 (stabiler und Testkanal), Ablehnen eines fertigen Updates mit späterem Update, kein Angebot einer
   Vorabversion im stabilen Kanal, Reparatur, Kette, Selbstheilung, Rückkehr zur vorherigen Version, blockierte
   Dateien, vorhandene Installation, Deinstallation.
5. Oberfläche Deutsch/Englisch, hell/dunkel, Skalierung; beschädigte Benutzerdaten.
6. Freigabebericht an den Inhaber. Nach ausdrücklicher Freigabe: Merge nach `main`, Tag `v1.21.0`, Veröffentlichung
   als „Latest“ durch den Release-Workflow.

Die übrigen Ergebnisse stehen im Freigabebericht. Die Erkennungsprüfung (Punkt 2) ist nach der Veröffentlichung in
Abschnitt 4.1 vollständig nachgetragen (Freigabe des Inhabers vom 06.12.2026).

### 4.1 Ergebnisse der Erkennungsprüfung (Benchmarks)

**Gemessener Stand:** Commit `8cfaacc` (E1/E2, Versionskennung zu dem Zeitpunkt noch „1.21.0-rc2“). Jeder
Lauf protokolliert Commit, sauberen Arbeitsbaum und Importpfad. Beide Stände wurden aus einer eigenen, sauberen
Arbeitskopie gemessen. **Vergleichsstand rc2:**
Commit `edd926c`. Er unterscheidet sich vom Tag `v1.21.0-rc2` nur in der Versionskennung und im Testerassistenten.
Die Commits zwischen `8cfaacc` und dem Release-Commit `e3ad456` ändern keinen Erkennungscode. Sie betreffen
Versionsnummer, Unterstützungstexte, Übersetzungen, Projektwiederherstellung, Fingerprint-Bibliothek, Smart Transfer
und Definitionseditor (#54–#59). Tag und veröffentlichte Dateien von `v1.21.0` bleiben unverändert.

**Daten:** Private Referenzdaten eines Datengebers (A2L/HEX), lokal ausgewertet. Veröffentlicht werden nur
zusammengefasste Werte je Linie, keine Dateien, Kennungen oder Kennfeldnamen. Die Entwicklungsdaten sind die Daten,
an denen entwickelt wurde. Der Holdout dient seit seiner ersten Messung **nur als Regressionsprüfung** und ist keine
unabhängige Validierung. Kein Modelltraining.

**Ergebnis:** Alle Funde sind **identisch mit rc2**. In allen 58 + 105 Abbildern stimmen alle Felder außer der
Laufzeit überein: Funde, Geometrie, Typ, Achsen, Verwechslungen. Regressionssatz, Negativbestand und
Funktionsauswertung ändern sich ebenfalls nicht. Die gewollte Änderung E2, die Kennzeichnung „Experimentell
(TriCore-Programmcode)“, betrifft nur Beleg- und Notiztexte und geht nicht in die Messung ein. E1 schaltet nur die
Anzeige der Funktionshypothesen ab.

**Entwicklungsdaten (58 Abbilder, gemessen 06.12.2026):**

| Linie | Abbild | n | verifizierbar | Funde | exakt | Recall | teilweise | Verwechslung | Typ richtig (unter exakten) | Achsen richtig | Laufzeit rc2 → 1.21.0 (s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| MEVD17.2 N55 | Kalibrierung | 9 | 9 894 | 6 063 | 4 837 | 0,489 | 355 | 798 | 93,2 % | 4 756/4 756 | 63 → 56 |
| MEVD17.2 N55 | Vollflash | 9 | 9 894 | 10 174 | 8 545 | 0,864 | 166 | 856 | 97,2 % | 8 466/8 466 | 135 → 118 |
| MSD80 N53/N54 | Kalibrierung | 21 | 17 107 | 10 031 | 7 091 | 0,415 | 1 072 | 1 805 | 89,7 % | 6 837/6 855 | 207 → 184 |
| MSD80 N53/N54 | Vollflash | 19 | 15 613 | 17 164 | 14 803 | 0,948 | 432 | 658 | 99,7 % | 14 682/14 713 | 256 → 226 |
| **Summe** | | **58** | **52 508** | **43 432** | **35 276** | **0,672** | 2 025 | 4 117 | 96,2 % | 34 741/34 790 | **661 → 584** |

**Holdout, nur Regression (105 Abbilder, gemessen 03.12.2026):**

| Linie | Abbild | n | verifizierbar | Funde | exakt | Recall | teilweise | Verwechslung | Typ richtig (unter exakten) | Achsen richtig | Laufzeit rc2 → 1.21.0 (s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| ME9 N40 | Kalibrierung | 3 | 1 024 | 824 | 413 | 0,403 | 183 | 221 | 93,5 % | 375/375 | 15 → 15 |
| MEVD17.2.3 B38 | Kalibrierung | 11 | 11 780 | 7 851 | 6 005 | 0,510 | 303 | 1 228 | 92,6 % | 5 961/5 970 | 66 → 62 |
| MEVD17.2.3 B38 | Vollflash | 11 | 11 780 | 11 290 | 8 783 | 0,746 | 203 | 1 366 | 95,0 % | 8 738/8 747 | 249 → 228 |
| MEVD17.2.3 B38 I12 | Kalibrierung | 4 | 3 099 | 2 312 | 1 518 | 0,490 | 97 | 488 | 91,6 % | 1 505/1 505 | 22 → 20 |
| MEVD17.2.3 B38 I12 | Vollflash | 4 | 3 099 | 3 172 | 2 233 | 0,721 | 83 | 516 | 95,2 % | 2 217/2 217 | 83 → 79 |
| MEVD17.2.3 B48 | Kalibrierung | 8 | 8 632 | 5 718 | 4 351 | 0,504 | 228 | 901 | 92,8 % | 4 312/4 320 | 49 → 41 |
| MEVD17.2.3 B48 | Vollflash | 8 | 8 632 | 8 100 | 6 340 | 0,734 | 149 | 953 | 95,0 % | 6 304/6 312 | 183 → 159 |
| MSD80 N43 | Kalibrierung | 11 | 10 253 | 5 834 | 4 401 | 0,429 | 530 | 850 | 88,4 % | 4 275/4 287 | 128 → 111 |
| MSD80 N43 | Vollflash | 10 | 9 009 | 10 075 | 8 761 | 0,972 | 184 | 324 | 99,8 % | 8 711/8 733 | 117 → 101 |
| MSV90 N52 | Kalibrierung | 19 | 13 340 | 7 331 | 4 156 | 0,312 | 1 174 | 1 951 | 68,1 % | 3 801/3 813 | 155 → 144 |
| MSV90 N52 | Vollflash | 16 | 10 722 | 11 529 | 9 727 | 0,907 | 157 | 352 | 97,4 % | 9 690/9 690 | 253 → 235 |
| **Summe** | | **105** | **91 370** | **74 036** | **56 688** | **0,620** | 3 291 | 9 150 | 93,1 % | 55 889/55 969 | **1 321 → 1 197** |

Begriffe wie im [Entwicklungsbericht 1.21.0](ENTWICKLUNG_1.21.0.md):
- *verifizierbar*: 2D-Kennfelder der A2L, deren Daten im Abbild nachprüfbar liegen.
- *exakt*: Lage und Form stimmen.
- *Recall*: exakt / verifizierbar.
- *Funde*: alle 2D-Funde, auch nicht bewertbare.

Der niedrige Typanteil bei MSV90-Kalibrierabbildern ist bekannt. Byte-Reihenfolge und Vorzeichen sind dort nicht immer
belegt und tragen dann „?“ (siehe Release Notes, Bekannte Einschränkungen).

**Weitere Prüfungen:**

| Prüfung | Umfang | Ergebnis rc2 → 1.21.0 |
|---|---|---|
| Regressionssatz | 15 Paare: 4 synthetische Strukturen, 8 synthetische Negativkontrollen, 3 lokale Referenzpaare | alle 15 **unverändert** (exakt, Funde, Präzision, 1D) |
| Negativbestand (Firmware ohne Bosch-/Siemens-Kennfelder: FOME, rusEFI, Speeduino) | 7 Abbilder | 549 Funde, unverändert. Davon **0 sicher falsch** und 549 unklar. Nach Beleg: 0 Code, 36 Struktur, 513 nur Datenmuster. Architektur 7/7 richtig erkannt. Laufzeit 127 → 113 s, Spitzenspeicher höchstens 68 MB |
| Funktionsauswertung ohne Codebelege | 28 Abbilder (9 MEVD17.2, 19 MSD80) | Ergebnisdatei **byte-identisch**. Laufzeit 2 259 → 2 021 s |
| Funktionsauswertung mit Codebelegen | dieselben 28 Abbilder | Ergebnisdatei **byte-identisch**. Laufzeit 5 440 → 4 569 s |

**Laufzeit und Speicher:** Alle Läufe liefen auf demselben Rechner. Ein erster Lauf der Entwicklungsdaten brach
ab, weil gleichzeitig die Testsuite lief: Es konnten keine weiteren Prozesse gestartet werden. Ein Fehler der
Erkennung war das nicht. Am 06.12. wurde der Lauf allein wiederholt. Die um etwa 10 % kürzeren Zeiten liegen im Bereich der
Schwankung zwischen Messtagen und werden **nicht** als Beschleunigung beansprucht. Spitzenspeicher je Abbild
erfassen die Benchmark-Läufe für Entwicklung und Holdout nicht. Die Werte des Entwicklungsberichts (Abschnitt 6a.6)
gelten unverändert, da sich der Erkennungscode nicht geändert hat.

**Grenzen:** Alle Werte stammen von einem Datengeber und sind nicht unabhängig bestätigt. Sie sind keine Zusage zur
Erkennungsgenauigkeit. Automatisch erkannte Kennfelder bleiben ungeprüfte Vorschläge ohne Schreibfreigabe.

Neue Referenzdaten, falls sie kommen, werden **vor der ersten Auswertung eingefroren** (Liste mit Hash, Herkunft,
Nutzungsrecht, Rolle) und nur als unabhängige Validierung gezählt, wenn an ihnen nichts entwickelt wurde.

## 5. Signaturen – Untersuchung (keine Schlüssel erzeugt)

### 5.1 Update-Signatur (Ed25519)

Bereits eingebaut, aber inaktiv: `core/signing.py` (RFC 8032, ohne Fremdbibliothek), `tools/sign_release.py`,
Signierschritt im Release-Workflow, Prüfung im Updater (Nachricht bindet Dateiname und SHA-256). Aktiv wird sie, wenn
`recognition/data/update_signing_key.pub` im Programm liegt; ab dieser Version **nimmt das Programm nur noch signierte
Updates an**.

Was vor dem Einschalten zu klären ist:

| Punkt | Befund / Vorschlag |
|---|---|
| Schlüsselerzeugung | offline auf einem vertrauenswürdigen Rechner, Datei außerhalb jedes Repositorys; nur nach Freigabe |
| Aufbewahrung | zwei Sicherungen offline (z. B. verschlüsselter USB-Stick an zwei Orten); Verlust = keine Updates mehr für Installationen mit diesem Schlüssel |
| Nutzung im Workflow | Secret nicht im Repository, sondern in einer **GitHub-Umgebung „release“** mit Pflicht-Freigabe, nur für Tags `v*`; der Signierschritt läuft nur dort |
| Schlüsselwechsel | `trusted_key()` kennt genau einen Schlüssel. Vorschlag für 1.22.0: Liste vertrauenswürdiger Schlüssel (alter + neuer), damit ein Wechsel ohne Neuinstallation möglich ist; vor dem ersten aktiven Schlüssel umsetzen |
| Übergang | Die erste Version mit Schlüssel wird selbst noch über SHA-256 angenommen (ältere Programme kennen keinen Schlüssel); ab ihr gilt die Signatur. In der Installer-QA prüfen: unsigniertes Update wird abgelehnt, signiertes angenommen |
| Kompromittierung | Ohne Widerrufsmechanismus nur über ein Update mit neuem Schlüssel; daher Pflicht-Freigabe und Offline-Aufbewahrung |

### 5.2 Code-Signatur (Authenticode)

Verhindert bzw. verringert SmartScreen-Warnungen und belegt den Herausgeber. Der Updater prüft eine vorhandene
Authenticode-Signatur bereits (ungültig → Abbruch). Möglichkeiten (Bedingungen und Preise vor einer Entscheidung beim
Anbieter prüfen):

| Weg | Merkmale |
|---|---|
| SignPath (Open-Source-Programm) | kostenlos für Open-Source-Projekte nach Prüfung; Signatur in der CI aus dem öffentlichen Quellstand; Zertifikat auf die Organisation „SignPath Foundation“ |
| Microsoft Trusted Signing (Azure) | Monatsgebühr, Identitätsprüfung; Verfügbarkeit für Einzelpersonen je nach Land vorab prüfen |
| Klassisches OV-Zertifikat | Schlüssel muss auf Hardware (HSM/Token oder Cloud-HSM) liegen; SmartScreen-Reputation baut sich erst mit Downloads auf |

Reihenfolge im Workflow: EXE signieren → ZIP und Installer bauen → Installer signieren → SHA-256 → Build-Herkunft
(Attestierung) → Ed25519-Signatur über die fertigen Dateien. Keine dieser Signaturen ist eine Aussage über die
Richtigkeit erkannter Kennfelder.
