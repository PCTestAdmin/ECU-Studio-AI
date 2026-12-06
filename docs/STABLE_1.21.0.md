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

Die Ergebnisse stehen im Freigabebericht; nach der Veröffentlichung werden sie hier nachgetragen.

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
