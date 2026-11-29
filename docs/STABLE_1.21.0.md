# Weg zu 1.21.0 stabil – Freigabekriterien und Freigabeplan

Stand: 29.11.2026. Zweig `release/1.21.0` (Basis: veröffentlichte Vorabversion `v1.21.0-rc2`, Commit `0df29ee`).
Dieser Zweig nimmt **nur** Änderungen auf, die für die stabile Veröffentlichung nötig sind: belegte Fehler,
Kennzeichnung oder Abschaltung nicht ausreichend abgesicherter Funktionen, Release-Dokumente. Keine neuen
Funktionen, keine Architekturänderungen; die Entwicklung von 1.22.0 läuft getrennt auf `feat/1.22-nextgen`.

**1.21.0 stabil wird nur nach ausdrücklicher Freigabe veröffentlicht.**

## 1. Rückmeldungen seit rc2 (tatsächlich)

| Quelle | Stand 29.11.2026 |
|---|---|
| GitHub-Issues (offen und geschlossen) | **0** – es wurde bisher kein Issue eröffnet |
| GitHub Discussions | **0** Beiträge (aktiviert, Kategorien vorhanden) |
| Eingereichte Testberichte des Tester-Assistenten | **0** |
| Installer- oder Update-Probleme | keine gemeldet |
| Abstürze, Performanceprobleme, Schreibkonflikte | keine gemeldet |
| Downloads `v1.21.0-rc2` (Setup / ZIP) | 2 / 2 (am Veröffentlichungstag) |
| Downloads `v1.21.0-rc1` (Setup / ZIP) | 10 / 10 |
| Zugriffe auf das Repository (14 Tage) | 431 Aufrufe, 166 verschiedene Besucher |

Es liegen also **keine externen Rückmeldungen** vor. Daraus folgt weder „fehlerfrei“ noch „bewährt“: Die Zahl der
Nutzer der Vorabversionen ist sehr klein. Deshalb gehört eine Testphase mit mehr Testern zum Plan (§ 4) –
Material dafür: [Anleitung für Beta-Tester](BETA_TESTER_ANLEITUNG.md), Issue-Vorlagen für Erkennungsberichte, Fehler
sowie Installation/Update (`.github/ISSUE_TEMPLATE/`).

## 2. Freigabekriterien

| Kriterium | Stand rc2 | Nachweis bzw. offene Arbeit |
|---|---|---|
| Keine bekannten kritischen Schreibschutzfehler | ✅ erfüllt | zentrale Schreibprüfung, M1 (Zellbreite der Achsen) behoben, 39 + weitere synthetische Tests ([Schreibsicherheit](EDIT_SAFETY_REVIEW.md)); keine Meldungen |
| Keine bekannten kritischen Absturz- oder Datenverlustprobleme | ✅ erfüllt (bekannt) | N4 im Tester-Assistenten behoben; keine Meldungen; Original wird nie verändert |
| Vollständige Testsuite erfolgreich | ✅ für rc2 | 1 553 lokal, 1 555 im Release-Build, 3.11/3.12, CodeQL; für die stabile Version erneut |
| Geprüfter Installer | ✅ für rc2 | Installer-QA 20/20 Läufe, 1 160 Prüfungen ([Vorlage rc2](RELEASE_READINESS_RC2.md) § 5); für die stabile Version erneut |
| Geprüfter stabiler Update-Kanal | 🟡 teilweise | rc2: NoOffer geprüft (stabiler Kanal bietet keine Vorabversion an). **Neu für stabil:** 1.20.1 bekommt 1.21.0 über den stabilen Kanal angeboten und installiert es; rc2 mit Testkanal bekommt 1.21.0 angeboten |
| Nachvollziehbare Bewertung der standardmäßig aktiven Erkennungsfunktionen | 🟡 vorgelegt | § 3 (dieses Dokument); Entscheidungen E1–E3 offen |
| Klare Kennzeichnung oder Abschaltung nicht ausreichend abgesicherter Funktionen | 🟡 offen | § 3: Funktionshypothesen und TriCore-Codebelege; Umsetzung nach Entscheidung |
| Vollständige deutsche und englische Release Notes | 📋 offen | `docs/RELEASE_NOTES_1.21.0.md` aus rc1/rc2 zusammenführen, Einschränkungen übernehmen |
| Transparenter Signaturstatus | ✅ dokumentiert | nicht signiert (weder Authenticode noch Update-Signatur); Untersuchung § 5 |
| Unabhängige Validierung | ❌ nicht vorhanden | keine neuen rechtmäßig nutzbaren Referenzdaten; Umgang: § 3 und § 4 |

## 3. Bewertung der standardmäßig aktiven Funktionen

Grundsatz: Eine Funktion ist in der stabilen Version **ab Werk aktiv**, wenn sie veröffentlicht und an Daten gemessen
ist, oder wenn sie nur zusätzliche Vorsicht erzeugt (mehr „?“, mehr Rückfragen, keine Schreibfreigabe). Eine
Funktion, die **Aussagen** liefert, deren Fehlerrate nur an den Daten eines Datengebers gemessen ist und die Nutzer
irreführen kann, wird in der stabilen Version **abgeschaltet oder sichtbar als experimentell getrennt**.

| Funktion | rc2 ab Werk | Beleglage | Vorschlag für 1.21.0 stabil |
|---|---|---|---|
| Mitgelieferte, geprüfte Definitionen | an | Identitätsprüfung je Datei | an |
| A2L/DAMOS, XDF, RomRaider, CSV | an | seit 1.15.0 veröffentlicht, Tests | an |
| Klassische Erkennung (C16x-Codeverweise, Datensätze, Achsen-Arrays, Datenmuster) mit Belegstufe | an | seit 1.15–1.19 veröffentlicht, historische Messungen | an |
| Erkennungsausbau 1.21.0-rc1 (TriCore-Verlagerung, Zeigertripel, gemischte Achsbreiten …) | an | Entwicklungsdaten und Holdout eines Datengebers (2D exakt rc1 32 058, Holdout 52 701) | an; in den Notes als „an Daten eines Datengebers gemessen“ |
| Nächste Generation rc2: TriCore-Codebelege (direkt geladene Werte widerlegen Datenmuster, Kennlinien aus Interpolationsroutinen) | an | nur TriCore-Linien eines Datengebers; Holdout nur Regression (56 688 exakt, 0 verloren) | **E2:** an lassen und je Fund als „experimentell (TriCore-Code)“ kennzeichnen – sie verringert Fehlfunde und erzeugt keine Schreibfreigabe |
| Datentyp mit Status und „?“ | an | erhöht nur Vorsicht | an |
| Zentrale Schreibprüfung, Zellbreite der Achsen | an | synthetische Tests aller Schreibwege | an (Sicherheitsfunktion) |
| **Funktionshypothesen** (Funktionsname je Tabelle über Beziehungen) | an (Prüfhilfe) | ohne Definition keine Namen; mit Teil-Definition hohe Präzision bei bekannten Funktionen, aber **bei unbekannten Funktionen nur falsche Namen** (verdeckte Funktionen 50 %: MEVD17.2 520, MSD80 5 803 falsche) | **E1: ab Werk aus**, einschaltbar als „Funktionshypothesen anzeigen (experimentell)“ |
| Funktionsgraph mit TriCore-Datenfluss | nur auf Aufruf (Menü) | zwei Linien eines Datengebers | auf Aufruf, Titel mit „experimentell“ |
| 32-Bit-Rohsuche, TCU-Wortpaar-Kurven | aus (Opt-in, „experimentell“) | keine Validierung | aus |
| Zwei kleine Lernmodelle (nur Umsortierung) | an | geklärte Herkunft, entfernen nichts | an (dokumentiert) |
| Checksummen-Korrektur | nur bewiesene Algorithmen | 199/199 Herstellerwerte (Bosch-Multipoint) | unverändert |
| Tester-Assistent | auf Aufruf | lokal, kein Netzwerk | an |
| Update-Suche | aus (Offline zuerst) | – | aus |

**Entscheidungen, die vor der Umsetzung nötig sind:**

- **E1 – Funktionshypothesen ab Werk aus?** Empfehlung: ja. Ein falscher, „stark gestützter“ Funktionsname ist die
  irreführendste Aussage der Vorabversion; ohne unabhängige Validierung gehört sie nicht in den stabilen Standard.
- **E2 – TriCore-Codebelege an lassen, aber je Fund kennzeichnen?** Empfehlung: ja (sie entfernen Fehlfunde; der Holdout
  zeigt keinen Verlust).
- **E3 – Release-Kandidat rc3 vor stabil?** Empfehlung: ja, wenn E1 umgesetzt wird (sichtbare Verhaltensänderung, eigene
  Installer-QA). Sonst kann die stabile Version direkt aus rc2 + Dokumenten entstehen.

## 4. Freigabeplan ohne neue Referenzdaten

Die stabile Version soll nicht daran scheitern, dass Referenzdaten weiterer Familien fehlen. Deshalb:

1. **Funktionsumfang trennen** (§ 3): Gemessenes bleibt Standard, Irreführendes wird abgeschaltet, Experimentelles
   bleibt sichtbar gekennzeichnet. Die Release Notes nennen für jede Erkennungsaussage ihre Datengrundlage
   („Daten eines Datengebers, zwei TriCore-Linien“) und geben keine allgemeine Gütezahl aus.
2. **Testphase rc2/rc3:** Beta-Tester-Material veröffentlichen (nach Freigabe), mindestens 14 Tage nach der letzten
   Vorabversion abwarten. Jede Meldung wird geprüft, belegte Fehler bekommen einen Regressionstest auf diesem Zweig.
3. **Blocker** für stabil sind nur belegte Fehler in Schreibsicherheit, Datenverlust, Absturz, Installer und Update –
   keine fehlenden Steuergerätefamilien und keine Gütewünsche.
4. **Release-Prüfung** wie rc2: vollständige Tests, GUI-Smoke, Firmware-Guard, Erkennung gegen rc2 (byte-identisch
   außer den gewollten Änderungen), Probelauf, Installer-QA mit den zusätzlichen Stable-Modi (§ 2), Release Notes.
5. **Ausdrückliche Freigabe**, dann Merge, Tag `v1.21.0`, Veröffentlichung als „Latest“ durch den Release-Workflow.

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

## 6. Nächste Schritte auf diesem Zweig

1. Entscheidungen E1–E3 einholen.
2. Nach Freigabe: Beta-Tester-Material veröffentlichen, Issue-Vorlagen nach `main` (dann Labels `detection` und
   `installer` anlegen).
3. E1/E2 umsetzen (mit Tests), `docs/RELEASE_NOTES_1.21.0.md` schreiben, Release-Prüfung wie in § 4.
