## Unveröffentlicht (Entwicklung 1.22.0)

- **Sicherheit: Lieferkette und Workflows (S6):** Alle GitHub Actions sind auf Commit-SHAs festgelegt. Release-Build
  und CI-Tests installieren Abhängigkeiten nur aus Lock-Dateien mit SHA-256 (`--require-hashes`). Der neue Workflow
  `security.yml` (manuell auf festem Commit, wöchentlich, bei Pull Requests mit Abhängigkeitsänderungen) führt
  pip-audit aus, erzeugt eine CycloneDX-SBOM, startet die Sicherheitstests und prüft Abhängigkeiten in Pull Requests.
  Installer-QA und Release-Probelauf laufen nur noch manuell auf einem festen Commit statt auf `qa/**`- und
  `release-dry-run/**`-Zweigen. Veröffentlichen kann ausschließlich ein gepushter Tag. Stand 08.12.2026: pip-audit
  findet keine bekannten Schwachstellen. Dokumentation: `docs/SUPPLY_CHAIN.md`; Tests: `tests/test_workflow_security.py`.
- **CodeQL #6 (py/redos):** Das Muster für C/C++-Deklarationen im Korpus-Werkzeug `tools/open_corpus.py` lässt
  Leerzeichen in `[ ]` nur noch auf eine Weise zu; vorher wuchs die Laufzeit bei `int 0[` gefolgt von wiederholtem
  ` ][` exponentiell (5,4 s bei 24 Wiederholungen). Gleiche Treffer wie vorher; nur Entwicklungswerkzeug, nicht im
  Programm 1.21.0 (`tests/test_open_corpus_regex.py`).
- **Fehlerbehebungen 1.22 (Issues #32, #33, #38, #40, #41, #53):**
  - **„Unterstützte Steuergeräte“ auf Englisch (#53, aus 1.21.0 übernommen):** Zusätzlich zur 1.21-Korrektur werden
    in der neuen Übersicht auch Steuergerätehersteller („nicht angegeben“), Architektur, Getriebebaureihe,
    Herstellerquelle und Messreferenz übersetzt, in Tabelle, Filtern und Detailansicht; die nur in 1.22 vorhandenen
    Katalogtexte stehen in derselben Übersetzungstabelle. Der Test prüft Kopfzeilen, Filterlisten und jede Zeile
    der gefilterten Tabelle samt Detailansicht in der englischen Oberfläche.
    Nach der Übernahme von main (strengere 1.21.0-Prüfung: unübersetzte Katalogtexte dürfen nur Namen sein) haben
    auch die Fahrzeug- und Quellenangaben der neuen Einträge MEVD17.2.3, MG1CS201 und DQ250 MQB eine englische
    Fassung; Adressen bleiben unverändert.
  - **MapNet-Lesartsuche (#32):** Eine ersetzte Lesart übernimmt keine Geometrie- und Prüfangaben des alten Kandidaten
    mehr (ECU-Adresse, Achswerte/-adressen/-objekte, Achstypen, Typalternativen, Belegstufe, Kalibrierrate); sie wird
    neu gelesen, als ungeprüft markiert und gegen die Dateigröße geprüft. Geprüfte, definitionsgestützte und
    gestridete Kandidaten werden nie durchsucht.
  - **Zeiger-Filter mit echten Achsbreiten (#33):** Der Filter gegen Kopf-Datensätze, deren Achsen auf
    Adresswörtern liegen, misst die Achsen mit dem Zelltyp, mit dem sie gelesen wurden (u16 mit Werten < 256, s8,
    u32/f32, Schrittweite), statt die Breite aus dem Wertebereich zu raten; unbekannter Typ: keine Widerlegung. Das
    Negativ-Benchmark-Werkzeug übergibt Achstyp und Schrittweite (es brach vorher bei der Nachprüfung ab). Gemessen
    gegen den unveränderten Stand: Entwicklungsdaten 58, Holdout 105, Regressionsgruppe 15 und Negativsatz
    unverändert (0 gewonnen, 0 verloren) – Korrektur einer Messung, an den vorhandenen Daten ohne Treffereffekt.
  - **Unterstützte Steuergeräte, Filter (#38):** Die Filteraktualisierung nutzt die vollständige Qt-6.10-Schnittstelle
    nur, wenn sie vorhanden ist; unter Qt 6.9 und älter wird der passende Weg genommen. Vorher blieb die Liste unter
    Qt 6.9 beim Tippen und Filtern unverändert.
  - **Funktionsfilter (#40):** „Funktion vorhanden“ ist ersetzt durch Funktion plus ausdrücklichen **Nachweis**
    (aktuell nachgewiesen · auch experimentell · jeder Nachweis, auch historisch; Standard: aktuell). Historische
    Messungen gelten nie als aktueller Nachweis; „Identifikation vorhanden“ zählt nur für die Steuergeräteidentifikation.
  - **Messungen in der Detailansicht (#41):** Methode mit Mindestgröße aus einer festen Methodentabelle (eine
    unbekannte Methode erhält keine geratene Größe), Abbildtyp, Datenrolle, Quellstand (Commit), Abbilder,
    Softwarestände, Referenz mit Vollständigkeit und alle erfassten Kennzahlen (2D, 2D ab 4 × 4, 1D, Kennlinien,
    Achsobjekte, Datentyp, Achsen, Verwechslungen, Laufzeit). Fehlende Werte heißen „nicht erfasst“, nie 0; Präzision
    nur bei vollständiger Referenz; aktuelle und historische Messungen getrennt.
- **Support-Datenbank erweitert: 36 → 387 Einträge (355 Motor-, 32 Getriebesteuergeräte).** Bosch EDC15/16/17,
  MD1/MG1, ME7/ME9/MED9/MED17/MEVD17/ME17 je Variante; Siemens/Continental MS41, MSV70/80, MSD81/87, MSS65, Simos,
  SID; Delphi, GM/Delco, Magneti Marelli, Mitsubishi Electric, Hitachi, Keihin, Valeo, Visteon, Transtron, Denso,
  Hyundai Kefico. Getriebe: VW-Konzern DQ/DL, ZF 6HP/8HP/9HP, Mercedes-Benz 7G/9G-Tronic und VGS, Aisin, Getrag,
  Siemens GS20 – Getriebebaureihe getrennt vom Steuergerät (eigenes Feld). Prozessorangaben aus einer Drittquelle
  (Kompatibilitätsliste eines Werkzeugherstellers) sind gekennzeichnet; unsichere Herstellerzuordnungen tragen einen
  Vermerk; Fahrzeuge nur mit Quelle (7 Einträge). **Die Erweiterung ist keine Erkennungszusage:** 7 Familien sind auf
  Entwicklungsdaten gemessen, 16 historisch, 240 nur über Kennungsmuster benennbar (an echten Dateien nicht gemessen),
  124 nicht getestet; kein Getriebesteuergerät ist gemessen. Nicht gemessene Varianten erhalten Prüfsummenverfahren
  anderer Varianten höchstens als „experimentell“.
- **Fenster „Unterstützte Steuergeräte“ neu:** Suche über Familie, Hersteller, Prozessor, Fahrzeug und Kennung;
  Filter nach Art (ECU/TCU), Fahrzeughersteller, Steuergerätehersteller, Architektur, Status und vorhandener Funktion;
  sortierbar (Status nach Rang), Detailansicht mit allen 13 Funktionen, Messungen, Grenzen und Quellen; Modell/Ansicht
  für schnelle Filterung; helles und dunkles Design über das App-Design; Oberfläche Deutsch/Englisch.
- **Identifikation:** Nennt die Bosch-EPK nur den Anfang einer Familie („MEVD“) und der Klartext genau eine Fortsetzung
  („MEVD17.2.3“), wird diese benannt. Eine Plattform-EPK (MED17), deren Projekt eine Familie der Matrix buchstabiert,
  ohne bestätigenden Klartext, liefert diese als **Alternative mit Beleg**, nicht als Ergebnis. An 163 privaten
  Abbildern (Entwicklungsdaten, Regel daran entworfen): richtig benannte Familie 14 → 60; 4 Abbilder nur mit Plattform,
  jetzt mit richtiger Alternative; 99 Abbilder (MSD80, MSV90, ME9-N40) ohne Familienkennung bleiben „unbekannt“ – es
  wird nichts aus Größe oder Aufbau geraten.
- **Prüfungen:** TCU-Einträge brauchen eine Getriebebaureihe, unbekannte Felder werden abgelehnt.
- **KI-Entwicklung (nur Werkzeuge und Messungen, kein Modell ersetzt, Scan-Ergebnisse unverändert):** offener
  Trainingskorpus aus rusEFI und FOME (GPL-3.0) mit Zählung unabhängiger Basistabellen (40 Kennfelder, 34 Kennlinien,
  35 Achsen aus 1.811 Fundstellen), versionierter Datenkatalog mit Prüfung, synthetischer Abbild-Generator mit 13
  Arten falscher Lesarten, Labor für BinaryNet/MapNet/Fusion mit Familien-Kreuzvalidierung und Messung am echten
  Scanner. Ergebnisse und Grenzen: [docs/KI_HYBRID_1.22.md](docs/KI_HYBRID_1.22.md).
- **KI-Arbeitspaket D (Erkennung geändert):** Das Strukturmodell v110 ist aus der aktiven Erkennung genommen
  (v113 bleibt aktiv); an 163 privaten Abbildern ging dabei keine exakte Karte verloren, +10 Verwechslungen, Scan
  rund 12 % schneller; `ECU_STUDIO_LEGACY_V110=1` stellt das alte Verhalten her. Neu, nur experimentell und
  standardmäßig aus: schnelle MapNet-Lesart-Suche (`ECU_STUDIO_EXPERIMENTAL_MAPNET=<Modell>`), die unbelegte
  Datenmuster-Kandidaten in Start/Zeilen/Breite korrigiert – Holdout +227 exakte Karten (231 gewonnen, 4 verloren),
  +6 % Laufzeit ggü. rc2; ersetzte Lesarten bleiben ungeprüft und gekennzeichnet. Der Tiefenscan mit KI-Vorschlägen
  ist auf echten Daten gescheitert (0 exakt) und bleibt aus. Nur ausgewertet, nicht eingebaut: MapNet als Ranker
  anstelle von v113 (Holdout +80/0, mit Suche +302 bei 306 gewonnen / 4 verloren; vorerst zu langsam, braucht
  Batch-Ranking und eigene Freigabe). Bericht: [docs/KI_PAKET_D_1.22.md](docs/KI_PAKET_D_1.22.md).

## Unveröffentlicht (nach 1.21.0, bereits auf main)

- **Englische Oberfläche ohne deutsche Reste:** Rechte Analyseleiste (Tooltips der Kennfeldliste, Präzisions- und
  Strukturnotizen, Achsenangaben), 2D-/3D-/Hex-Ansicht samt gezeichneter Texte, Versionsvergleich, Smart Map Transfer,
  mathematischer Kennfeldabgleich, Kennfeldgruppen, Funktionsgraph, Integritäts- und Quellenberichte zeigen auf
  Englisch keine deutschen Texte mehr. Ursachen statt Einzelfälle behoben:
  - Übersetzung: Notizen aus mehreren Sätzen werden Satz für Satz übersetzt; eine einzeilige Vorlage greift nicht
    mehr über mehrere Zeilen eines Tooltips; Vorlagen für ganze `·`-Statuszeilen gehen der Zerlegung in Teile vor;
    angehängte Notizen (mit führendem Leerzeichen im Katalog) gelten auch als eigenständiger Satz.
  - Qt: Kopfzeilen und Einträge von Baumansichten werden übersetzt; Elemente, die erst nach dem Öffnen eines
    Fensters erscheinen (Editor-Tabs), werden beim Anzeigen übersetzt. Programmlogik liest weiter die Originalwerte.
  - Katalog: rund 100 neue Einträge; `i18n_extract` erfasst jetzt auch Spaltenköpfe, Baumzeilen und einzelne Wörter
    in Tabellenköpfen (`Rangwert`, `Quelloffset`).
  - Neuer Test `tests/test_english_ui_audit.py`: öffnet das echte Hauptfenster auf Englisch mit dem synthetischen
    Showcase, jede Analyseansicht und jeden Dialog mit Daten, und sammelt alle sichtbaren Texte, Tooltips,
    Tabellenzellen, Baumzeilen, Statusmeldungen und gezeichneten Texte. Nichts wird ausgeblendet; ausgenommen sind
    nur Daten (Dateiname) und zitierter Lizenztext.
  - Programmansichten mit den Korrekturen neu erzeugt und für die nächste veröffentlichte Version unter
    `docs/brand/next-release/` abgelegt; die README zeigt bis dahin weiter die Ansichten der stabilen Version 1.21.0.
  - Die deutsche Oberfläche ist unverändert (ohne Englisch wird nichts gepatcht); Programmlogik und gespeicherte
    Projekte bleiben sprachunabhängig.
- **Downloadstatistik ([docs/DOWNLOAD_STATISTICS.md](docs/DOWNLOAD_STATISTICS.md)):** Release-Workflow und
  Installer-QA laden veröffentlichte Dateien nicht mehr in jedem Job neu. Ein Job holt sie einmal, aus einem Cache mit
  an die SHA-256 gebundenem Schlüssel; jede Wiederverwendung wird gegen GitHubs Digest und die veröffentlichte
  `.sha256` geprüft, eine beschädigte Kopie verworfen. Eigene Abrufe und Cache-Treffer werden protokolliert
  (`ledger-*`-Artefakte, keine Nutzerdaten). Nach der Veröffentlichung prüft der Workflow die veröffentlichten Dateien
  über ihren GitHub-Digest und das reale Update-Angebot der Vorversion, ohne Download. Neues Werkzeug
  `python -m ecu_studio.tools.release_assets` (stdlib). Die Download-Badges sind dauerhaft entfernt, das README
  nennt keine Downloadzahl mehr (ein Test verhindert ihre Rückkehr); die Zahlen stehen nur in der Downloadstatistik.
  Bestehende Releases bleiben unverändert.
  - **Genau ein Validierungsdownload je neuer Veröffentlichung:** Setup und ZIP werden einmal über den öffentlichen
    Downloadweg geladen und Byte für Byte gegen Build und GitHub-Digest geprüft (`validate-download`, Protokoll
    `validation-download` im Artefakt `ledger-publish`).
  - **Validierungsnachweis und Wiederaufnahme:** Jede Phase der Veröffentlichung (veröffentlicht und geprüft,
    Validierungsdownload je Datei, Update-Angebot) wird als Commit-Status `release-validation/<tag>/<phase>`
    festgehalten, vor dem Anlegen als `pending`. Ein erneuter Lauf für ein bestehendes Release legt nichts an und
    lädt nichts hoch. Er holt nur die offenen Prüfungen nach und lädt nie eine bereits bestätigte Datei. Ohne
    Nachweis, als Entwurf, bei unbestätigter Veröffentlichung oder nachträglich veränderter Datei bricht er ohne
    Download ab. Die bloße Existenz eines Releases gilt nicht mehr als erfolgreiche Validierung.
  - **Cache-Übernahme:** Ein Test stellt sicher, dass `release-asset-cache.yml` auf `main` genau die Einträge
    (Schlüssel und Pfad) anlegt, die Tag-Läufe und `qa/**`-Zweige lesen.
  - **Cache-Ausfälle:** Cache-Schritte laufen mit `continue-on-error`; jeder Lauf prüft auf einer Kopie des echten
    Eintrags, dass Offline-Jobs abgeschnittene, fremde und leere Kopien ohne Download ablehnen (`cache-check`).
  - **Isolierte Prüfung der Veröffentlichung:** `tests/test_release_publish_simulation.py` führt die Skripte des
    Jobs `publish` gegen ein nachgebildetes GitHub aus (stabil, RC, veränderte Datei, verändertes Fremd-Release,
    erneute Läufe nach gescheitertem Validierungsdownload oder Update-Angebot, ohne Nachweis, als Entwurf),
    ohne Tag, Release oder Anfrage an GitHub.
  - **Installer-QA:** Das Testgerüst liegt jetzt im Entwicklungszweig (läuft weiterhin nur auf `qa/**`);
    `installer_test.ps1` verlangt `-ReleaseCache` und lädt selbst nichts.
  - **CodeQL-Hinweise (#4, #5):** Der lokale HTTPS-Ersatzserver der Installer-QA lässt nur noch TLS 1.2 und neuer
    zu; ein Test prüft API-Adressen über den Hostnamen statt über eine Teilzeichenkette. Nur QA- und Testcode.
- **README neu gestaltet:** englische Hauptseite und vollständige deutsche Fassung (`README.de.md`) mit Banner,
  echten Programmansichten (synthetische Daten, hell/dunkel), Ablaufgrafik, Ergebnisgrafik der 1.21.0-Messung und
  Steuergeräteklassen. Einheitliches Bildmaterial unter `docs/brand` mit Erzeugungsskripten, neues Vorschaubild
  `docs/images/social-preview.png` (ersetzt die überholte Angabe „gemessene Konfidenz“). Keine Downloadzahl;
  Programmcode unverändert.
  - Abschnitte „Lokale KI, die Regeln entscheiden“ (die beiden ausgelieferten Modelle mit Trainingsdaten und Rolle,
    Funktionshypothesen standardmäßig aus, Netzwerkzugriffe nur auf Anforderung) und „Smart Map Transfer“.
  - Aufklappbereich mit 2D-Bearbeitung, Hex-Editor und Smart-Map-Transfer-Vorschau; alle Programmansichten neu
    erzeugt, ohne ausgeblendete Bereiche (`render_screens.py`). Die englische Fassung nennt offen, dass 1.21.0 in
    einzelnen Analysetexten und Dialogen noch Deutsch zeigt.
  - Steuergerätetabelle trennt Entwicklungsdaten und historischen Holdout; keine Vergleiche mit anderen Programmen.

## 1.21.0 (03.12.2026) – stabile Version

Erste stabile Version der Linie 1.21. Gegenüber 1.20.1 enthält sie alles aus 1.21.0-rc1 und 1.21.0-rc2 (Abschnitte
unten, Überblick in den [Release Notes](docs/RELEASE_NOTES_1.21.0.md)) und zusätzlich:

- **Entscheidungen für 1.21.0 Stable (docs/STABLE_1.21.0.md, Abschnitt 3):**
  - **Funktionshypothesen ab Werk aus (E1):** Die Filter „Funktion …“ der Kennfeldliste und der Funktionstext der
    Detailansicht erscheinen erst nach *Werkzeuge → Funktionshypothesen anzeigen (experimentell)*; die Wahl bleibt
    gespeichert, der Programmstart speichert nichts. Ist beim Ausschalten ein Funktionsfilter aktiv, zeigt die Liste
    wieder alle Kennfelder. Achsprüfhilfen bleiben eingeschaltet. Der Funktionsgraph trägt „experimentell“ im Titel.
  - **TriCore-Codebelege gekennzeichnet (E2):** Funde, die auf den in rc2 neuen Codebelegen beruhen (Kennlinienroutinen,
    Achsen, die nur der Code als Achse liest, die beiden Achssuchen einer Routine), beginnen in Beleg und Notiz mit
    „Experimentell (TriCore-Programmcode)“. Funde der vorher veröffentlichten Verfahren bleiben unmarkiert; Geometrie,
    Herkunft und Prüfstatus ändern sich nicht, und kein Fund erhält dadurch eine Schreibfreigabe.
- **Stabilität vor 1.21.0 Stable (Issues #42–#52):**
  - **Start trotz beschädigter lokaler Daten (#42):** Lässt sich die Definitionsdatenbank, die Fingerprint-Bibliothek
    oder das Projektverzeichnis nicht öffnen (ungültiges JSON, keine SQLite-Datei, Datei einer neueren Version,
    gesperrt, fehlende Schreibrechte), startet das Programm im gekennzeichneten eingeschränkten Modus mit einem
    vorübergehenden Ersatz. Die betroffene Datei wird nie gelöscht, repariert oder überschrieben. Der Fehler steht im
    lokalen Startprotokoll; scheitert das Hauptfenster selbst, erscheint eine Meldung statt eines stillen Abbruchs.
  - **Update und Wiederherstellung (#43, #44, #48):** Wird das Schließen abgelehnt (laufende Analyse, ungespeicherte
    Arbeit), verfällt das bestätigte Update bzw. die Wiederherstellung; ein späteres Schließen startet nichts mehr.
    Update-Threads werden beim Schließen begrenzt beendet, späte Antworten zeigen keine Dialoge mehr, ein zweiter
    Download während eines laufenden wird abgelehnt. Unerwartete Serverantworten, nicht anlegbare Update-Ordner und
    gesperrte Zieldateien werden als verständlicher Fehler gemeldet; nie bleibt ein unvollständiges Paket als bereit
    liegen.
  - **Selbsttest nach dem Update (#46):** prüft nur noch die Laufzeit, mit Wegwerf-Ordnern für alle veränderlichen
    Daten; er liest, migriert oder schreibt weder Benutzerdatenbanken noch die Registry.
  - **Analyse hängt nicht mehr (#47):** Ein Arbeitsschritt, der selbst mit `TimeoutError` endet, wurde als „noch nicht
    fertig“ endlos weiter abgefragt; jetzt wird der Fehler gemeldet. Die Worker-Zahl wird auf die Grenze von Windows
    beschränkt.
  - **Projekte öffnen (#45, #49):** Alle Abschnitte (Kennfelder, Lesezeichen, Prüfprotokoll, Versionen,
    Änderungsprotokoll) werden aus einem Lesevorgang geprüft, bevor der Arbeitsbereich ersetzt wird; ein fehlerhaftes
    Projekt lässt den aktuellen Stand unverändert. Stimmt die Originaldatei am gespeicherten Pfad nicht mehr, bietet
    das Programm die per SHA-256 geprüfte Sicherung des Projekts an, statt das Öffnen zu verweigern; eine falsche
    Sicherung wird weiterhin abgelehnt, die externe Datei nie verändert.
  - **Versionsvergleich (#50, #52):** meldet geänderte Definitionen mit den betroffenen Feldern (Skalierung,
    Byte-Reihenfolge, Achsen, Strides …), getrennt von reinen Prüfstatus-/Anmerkungsänderungen; mehrdeutige gleiche
    Namen werden nicht geraten. Geänderte Füllbytes zwischen den Zellen gepaddeter Kennfelder zählen nicht mehr als
    Kennfeldänderung. Der Schreibschutz-Bereich bleibt unverändert.
  - **Namensübertragung (#51):** Verschobene Vorschläge übernehmen die ECU-Adresse und nicht bestätigte externe
    Achsobjekte des Schwesterstands nicht mehr; beides steht nur noch als Herkunft im Hinweis.
  - **Unterstützungsübersicht (#39):** Fehlt bei einer Messung die Zahl exakter Kennfelder, erscheint sie nicht mehr
    als 0; unvollständige Messungen werden nicht mitgezählt und als solche genannt.
  - **„Unterstützte Steuergeräte“ auf Englisch (#53):** Spaltenköpfe, Hinweiszeile, Abschnittstitel, Messzeilen und
    die Katalogtexte (Hinweise, Grenzen, Bedarf, Prozessorquelle, Messgrenzen) erschienen in der englischen Oberfläche
    deutsch. Die Oberflächentexte stehen jetzt als Deutsch/Englisch-Paare im Dialog, die Katalogtexte kommen aus einer
    geprüften Übersetzungstabelle (`recognition/data/ecu_support_en.json`, mit Vorlagen für die erzeugten Sätze).
    Ein Test schlägt fehl, sobald ein im englischen Dialog gezeigter Text noch deutsch ist.
  - **Restliche deutsche Katalogtexte (#54):** 17 Texte ohne Umlaute und ohne Wörter der Prüfliste (z. B. Motor- und
    Quellenangaben, Bedarf, Grenzen der Korrektur) blieben auf Englisch deutsch. Sie sind übersetzt; ein Test verlangt
    jetzt, dass jeder unübersetzt gebliebene Katalogtext nur aus Namen und Kennungen besteht.
- **Abschließende Prüfung (Issues #55–#59):**
  - **Automatische Wiederherstellungsprojekte (#55):** wurden neben dem Projekt als `<Name>.recovery.ecustudio`
    gespeichert und konnten dort ein gleichnamiges, ausdrücklich gespeichertes Projekt überschreiben; zwei ungespeicherte
    Arbeitsbereiche mit derselben Firmware teilten sich eine Datei. Sie liegen jetzt nur noch im Programmordner
    `.ecu_studio_ai\recovery` des Benutzers, je Fenster und Arbeitsbereich eine eigene Datei
    (`<Projektname>-<SHA-256-Anfang>-<Kennung>.ecustudio`, Pfad in der Statuszeile). Eine Datei wird nur ersetzt,
    solange sie genau den zuletzt von diesem Fenster geschriebenen Inhalt hat; sonst entsteht eine neue. Vorhandene
    Wiederherstellungsdateien bleiben unverändert und lassen sich wie bisher als Projekt öffnen.
  - **Übergroße Originaldatei (#56):** Lag am gespeicherten Pfad statt des Originals eine Datei über 128 MiB, brach das
    Öffnen ab, ohne die geprüfte Sicherung des Projekts anzubieten. Die Datei wird weiterhin nicht gelesen; das Programm
    nennt die Größengrenze und bietet nach Rückfrage die per SHA-256 geprüfte Sicherung an. Eine falsche oder ebenfalls
    zu große Sicherung wird nie übernommen.
  - **Smart Transfer und Achsrollen (#57):** Die hinterlegten Achsrollen (z. B. Motor- und Turbinendrehzahl) wurden
    nur beim Umrechnen auf neue Achsen verglichen. Unterschiedliche oder vertauschte Rollen blockieren jetzt auch die
    direkte Übertragung; fehlen sie bei einem der beiden Kennfelder, nennt der Beleg, dass sie nicht verglichen wurden.
  - **Definitionseditor und Prüfstatus (#58):** Eine geänderte Einheit des Kennfelds oder einer Achse setzt den
    Prüfstatus jetzt wie jede andere technische Änderung zurück. Eine erneute Bestätigung gilt nur für den Stand, für
    den sie gegeben wurde; eine spätere Änderung im Dialog hebt sie wieder auf.
  - **Fingerprint-Bibliothek (#59):** Speicherten zwei Fenster nacheinander, konnte das zweite die Einträge des ersten
    verlieren. Gespeichert wird jetzt unter einer Sperrdatei, zusammengeführt mit dem aktuellen Stand auf dem Datenträger
    (bei gleichen Bytes gilt der zuerst gespeicherte Eintrag) und atomar ersetzt. Eine unlesbare Bibliothek wird nie
    überschrieben; ist die Sperre belegt, erscheint eine Meldung statt eines Schreibvorgangs.
- **Support-Matrix aktualisiert und neu aufgebaut:** eine einzige versionierte Quelle
  (`recognition/data/support/catalog.json` und `measurements.json`), daraus erzeugt die App-Daten und
  [docs/ECU_SUPPORT_MATRIX.md](docs/ECU_SUPPORT_MATRIX.md). Status je Funktion (13 Funktionen, z. B. Identifikation,
  1D/2D-Erkennung, Achsen, Checksum-Prüfung/-Korrektur) mit acht Statuswerten von „unabhängig validiert“ bis „nicht
  unterstützt“. Messungen mit Programmversion, Commit, Datum, Datenrolle (Entwicklung, Holdout, Regression) und
  Abbildart (Vollflash/Kalibrierbereich); 2D ab 2 × 2 und ab 4 × 4 werden nie zusammengezählt, fehlende Werte stehen
  als „–“, nie als 0 %.
- **Veraltete Angaben korrigiert:** Messungen vom 21.10.2026 (1.15/1.16) sind als *historisch* gekennzeichnet; die alten
  Status „validiert“/„teilweise“ entfallen. Neu aufgenommen mit den Messungen von 1.21.0-rc2: Bosch MEVD17.2,
  MEVD17.2.3, ME9 (N40) und Siemens MSD80, MSV90 (auf Entwicklungsdaten gemessen, Holdout nur als Regression); mit
  rc2 wiederholt: MS42, MS43, MSD80-Vollflash. Nichts davon ist unabhängig validiert. 33 → 36 Einträge
  (ECU), keine TCU.
- **Prüfungen:** `python -m ecu_studio.tools.support_matrix validate|build --check` und Tests erkennen doppelte
  Einträge, widersprüchliche Familiennamen, Präzision ohne vollständige Referenz, lokale Pfade und Messungen einer
  anderen Versionslinie; die Matrix muss für die Programmversion geprüft sein, sonst schlägt ein Test fehl.
- **Fenster „Unterstützte Steuergeräte“:** neue Spalten (Art, Hersteller, Status, gemessene 2D-Erkennung,
  Identifikation, Checksum-Prüfung) und eine Detailansicht je Eintrag mit allen Funktionen, Messungen, Grenzen und
  Quellen. Keine Angabe ist eine Flashfreigabe.

## 1.21.0-rc2 (29.11.2026) – Release Candidate (experimentelle Vorabversion)

Experimentelle Vorabversion zum Testen, nicht für den produktiven Einsatz. Inhalt: die Entwicklung nach 1.21.0-rc1 (Abschnitt
darunter, PR #30). Alle automatisch erkannten Kennfelder, Achsen und Funktionsnamen bleiben **ungeprüfte
Vorschläge**. Messwerte stehen bewusst nicht hier: Sie stammen aus privaten Referenzdaten eines Datengebers und sind
nicht unabhängig bestätigt ([Entwicklungsbericht](docs/ENTWICKLUNG_NEXTGEN.md)).

- **Mehr Belege aus dem Programmcode (TriCore, experimentell):** direkt geladene Adressen widerlegen Datenmuster,
  Achsen und Kennlinien aus Interpolationsroutinen, Breite aus Lücken mit mehreren Aufrufen derselben Routine.
- **Mehr „?“ statt stiller Wahl:** Wertebreite, Vorzeichen und Byte-Reihenfolge mit Status und Beleg; offene
  Byte-Reihenfolge macht auch das Vorzeichen offen.
- **Achsen und Funktionen mit Beleg:** Achsenreferenzen, vier Zustände der Achsidentität (gleiche Werte verbinden
  nie zwei Achsen), Funktionshypothesen mit Status (Prototyp), Prüffilter und Funktionsgraph.
- **Sichere Bearbeitung:** Jede Änderung wird unmittelbar vor dem Schreiben zentral geprüft; betroffene Kennfelder
  und Achsen werden genannt und müssen bestätigt werden; Schreiben in gemeinsame Achsen unbekannter Identität wird
  abgelehnt, bis die Achse technisch geklärt ist.
- **Zellbreite gespeicherter Achsen (Release-Fix):** Die Schreibprüfung schützt jede gespeicherte Achse mit ihrer
  tatsächlichen Zellbreite (u8/s8, u16/s16, u32/s32/f32) statt pauschal 2 Byte je Stützstelle; vorher war die obere
  Hälfte von 32-Bit- und Float-Achsen ungeschützt. Der Zelltyp ist ein eigenes Merkmal (A2L `AXIS_PTS`/
  `RECORD_LAYOUT`, XDF mit Stützstellenabstand, Erkennung; im Definitionsdialog ausdrücklich zu wählen), nie der
  Datentyp der Werte. Unbekannte Breite (ältere Projekte und Map-Packs) wird mit 4 Byte geschützt, widersprüchliche
  Breiten werden angezeigt und gemeinsame Achsen dann abgelehnt; die Kopiensuche vergleicht die volle Breite. Eine
  technische Klärung verwendet ihre Zellbreite, kann eine belegte nicht verkleinern und verfällt mit Firmware,
  Layout, Zellbreite oder Nutzern. Erkennungsergebnisse unverändert.
- **Lokaler Erkennungstest für Tester:** Assistent unter Werkzeuge, nur Zählwerte, Export nur nach Vorschau und
  Zustimmung, nichts wird gesendet.
- **Nicht signiert** (weder Authenticode noch Update-Signatur); Prüfung per SHA-256.

## Nach 1.21.0-rc1 – Einzelheiten (enthalten in 1.21.0-rc2)

Entwicklungszweig `feat/post-rc1-recognition-nextgen`, Draft-PR. Messung und Grenzen:
[ENTWICKLUNG_NEXTGEN.md](docs/ENTWICKLUNG_NEXTGEN.md). Alle automatisch erkannten Kennfelder bleiben **ungeprüfte
Vorschläge**; kein Modelltraining, keine automatische Flashfreigabe.

- **Weniger Fehlzuordnungen durch Codebelege (TriCore, experimentell):** Adressen, die der Programmcode direkt über
  ein globales Basisregister lädt, beginnen je ein eigenes Objekt. Eine nur aus dem Werteverlauf gefundene Fläche,
  in der eine solche Adresse innen liegt, wird verworfen (Schalter `LOADED_REFUTES_PITCH`).
- **Codebeleg wird nicht verdrängt:** Ein Kandidat mit Programmcode-Beleg gewinnt eine Überschneidung gegen einen
  reinen Datenmuster-Fund auch dann, wenn er innerhalb einer früher beginnenden glatten Fläche liegt. Gespeicherte
  Datensatzköpfe behalten die bisherige Ausnahme (Schalter `CODE_EVIDENCE_ALWAYS_WINS`).
- **Datentyp mit Status und Quelle:** Wertebreite, Vorzeichen und Byte-Reihenfolge je mit „bestätigt“,
  „abgeleitet“, „alternativ“ oder „unbestimmt“ und dem Beleg (Detailansicht). Achsen und Kennlinien halten das andere
  Vorzeichen offen („?“), wenn die Werte es nicht entscheiden.
- **Umrechnung mit Herkunft:** Faktor, Offset und Einheit nennen ihre Quelle (z. B. A2L `COMPU_METHOD` mit Art).
  Erkannte Tabellen und nicht unterstützte Umrechnungen bleiben ausdrücklich Rohwerte. A2L-Grenzen
  (LowerLimit/UpperLimit) werden gelesen und können nur widersprechen, nie bestätigen.
- **Funktionsebene (Prototyp):** A2L `FUNCTION`/`DEF_CHARACTERISTIC` wird gelesen. Für Tabellen ohne Definition
  eine Funktionshypothese mit Status (Bestätigt, Stark gestützt, Vermutet, Unbekannt) und Belegen – nur aus
  gemeinsamer Achse, gleicher Coderoutine oder direkter Nachbarschaft zu Tabellen mit bekannter Funktion. Werte
  benennen nie eine Funktion; ohne Beleg bleibt sie „Unbekannt“. Anzeige in der Detailansicht und im
  Funktionsgraph.

### Qualitätsphase 6 (25.11.2026, nicht veröffentlicht)

Zahlen aus Entwicklungsdaten, nicht unabhängig validiert; der Holdout nur als Regression:
[Bericht § 11](docs/ENTWICKLUNG_NEXTGEN.md#11-qualitätsphase-6-25112026-schreibsicherheit-erkennungsqualität-tester-assistent-vorbereitung-rc2).

- **Zentrale Schreibprüfung:** Alle Schreibwege (Zelle, Hexansicht, Fläche, Stapel, Rezept, Übertragung,
  Wiederherstellung, Checksummen- und Tabellenkorrektur, Skripte) laufen über eine Prüfung unmittelbar vor dem
  Schreiben. Ohne Freigabe wird jedes Schreiben abgelehnt, das andere Kennfelder oder gespeicherte Achsen berührt.
  Eine Ablehnung bei unbekannter Achsidentität hebt keine zweite Bestätigung auf; nur eine technische Klärung mit
  Speicherbereich, Punktzahl, Zellbreite, Nutzern und Herkunft, die verfällt, wenn sich Firmware, Layout oder
  Nutzer ändern. Korrekturen schreiben als eine Transaktion; widersprüchliche Rezepte werden abgelehnt.
- **Schreibprüfung schnell genug für große Definitionen:** Die erste Fassung brauchte je Zelle bei vielen
  Kennfeldern spürbar Zeit (synthetisch 3 000 Kennfelder: 613 ms); jetzt wächst der Aufwand nur linear und prüft nur
  Achsen nahe dem Schreibbereich, mit gleichem Ergebnis.
- **Verwaiste Kennlinienachsen** füllen Lücken nur mit mindestens drei Stützstellen (`ORPHAN_MIN_POINTS`, allgemeine
  Regel, holdout-abgeleitet): behebt die drei in QP5 neuen unmarkierten Breitenfehler; Entwicklungsdaten
  unverändert. Holdout nur als Regression: unmarkiert falsche Breiten MEVD17.2.3-B38I12 3 → 0, sonst
  alles gleich (2D und 1D exakt, 0 verloren).
- **Tester-Assistent:** Werkzeuge → Kennfelderkennung überprüfen (lokaler Test) … – sieben Schritte, Analyse im
  Hintergrund mit Abbruch, Export nur nach Vorschau, Häkchen und Dateiwahl, freiwilliges Feedback mit festen
  Antworten; keine Übertragung. Gleicher Bericht wie das Kommandozeilenwerkzeug.
- **Benchmark-Vorprüfung:** Gewertete Läufe prüfen Importpfad, Commit und unveränderten Quellbaum und speichern ihre
  Herkunft; ein Lauf, während dessen sich der Quellcode änderte, wurde verworfen und wiederholt.
- **Untersucht, keine Regel möglich:** 41 unmarkierte falsche Breiten und 48 Vorzeichen (in Klassen mit Tausenden
  richtiger Funde gleicher Form), gemeinsame Achsen MEVD17.2 (Nutzertabellen werden nicht gefunden).
- **Doppellücken-Regel:** 13 synthetische Gegenbeispiele, bekannte Grenze als Test festgehalten.
- **Release-Vorbereitung 1.21.0-rc2:** Review von PR #30, Versionsplan, tatsächlicher Signaturstatus, Release-Notes-
  Entwurf ([Entscheidungsvorlage](docs/RELEASE_READINESS_RC2.md)). Nichts veröffentlicht.

### Qualitätsphase 5 (25.11.2026, nicht veröffentlicht)

Zahlen aus Entwicklungsdaten, nicht unabhängig validiert; der Holdout nur als Regression:
[Bericht § 10](docs/ENTWICKLUNG_NEXTGEN.md#10-qualitätsphase-5-25112026-code-kennlinien-achsidentität-sichere-bearbeitung).

- **Kennlinien aus dem Programmcode (TriCore, experimentell):** Eine Routine, die Kennlinien aus ihrem eigenen
  Datensatz (`n, X[n], W[n]`) interpoliert, wird als Kennlinienroutine erkannt, wenn bei mindestens 60 % ihrer Ziele
  genau `n` Werte bis zum nächsten im Code genannten Objekt folgen. Jeder Aufruf benennt dann eine Kennlinie; die
  Breite kommt aus der exakten Lücke oder ist mit „?“ als nur aus der Routine abgeleitet markiert. Das Vorzeichen
  wird nicht aus der Routine übernommen. Achsen solcher Kennlinien nur zusammen mit der Kennlinie (Schalter
  `CODE_CURVES`, `CURVE_ROUTINE_SIGN`, `CURVE_AXES_WITH_CURVE`). Entwicklungsdaten: exakte 1D-Funde MEVD17.2
  44 801 → 50 829, MSD80 68 044 → 75 008, 0 verloren.
- **Breitenregel „Doppellücke“:** Eine exakte 16-Bit-Passung, in deren Lücke auch zwei Bytetabellen passen, ist nur
  eine schwache Stimme; einige Aufrufe derselben Routine entscheiden (`DOUBLE_GAP_WEAK`). Behebt 18 auf dem Holdout
  verlorene Kennfelder (Regression, keine Validierung); Entwicklungsdaten unverändert.
- **Achsidentität:** Gemeinsame Achsen tragen einen von vier Zuständen – eindeutig gemeinsam (Definition),
  plausibel gemeinsam, wertgleich, unbekannt. Gleiche Werte begründen nie eine gemeinsame Achse; eine wertgleiche
  Kopie an anderer Adresse macht die Identität „unbekannt“. Entwicklungsdaten: „plausibel gemeinsam“ 1 832 von 1 832
  richtig, alle 34 falsch zusammengelegten Achsobjekte „unbekannt“.
- **Sichere Bearbeitung:** Vor jedem Schreiben (Zelle, Fläche, Stapel, Rezept, Übertragung) werden Überschneidungen
  mit anderen Kennfeldern und gemeinsamen Achsen mit allen betroffenen Kennfeldern und Adressen angezeigt und müssen
  bestätigt werden. Schreiben in eine gemeinsame Achse mit unbekannter Identität wird abgelehnt. Keine automatische
  Weitergabe; Original und Rückgängig/Wiederholen bleiben unverändert.
- **Kennlinien-Datensätze widerlegen Muster mit Beginn im Datensatz** (`CURVE_RECORD_REFUTES_PITCH_START`): die 17 in
  Qualitätsphase 4 verlorenen MSD80-1D-Funde sind zurück, ohne Adressregel.
- **Vorzeichen folgt offener Byte-Reihenfolge:** Ist die Byte-Reihenfolge offen, ist auch das Vorzeichen offen („?“);
  keine Anzeige „Vorzeichen bestätigt“ neben offener Byte-Reihenfolge mehr. Unmarkiert falsche Vorzeichen MEVD17.2
  9 → 0.
- **Endstand (Entwicklungsdaten):** exakte 2D-Kennfelder 35 226 → 35 276, Verwechslungen 4 478 → 4 117, 0 verloren;
  1D 0 verloren. Holdout nur als Regression: 56 543 → 56 688 exakt, 0 verloren, Verwechslungen 9 744 → 9 150.
- Das 8-Bit-Experiment für Kennlinien (`CURVE_U8_BY_HEAD`) bleibt aus (synthetisches Gegenbeispiel).

### Qualitätsphase 4 (25.11.2026, nicht veröffentlicht)

Zahlen aus Entwicklungsdaten, nicht unabhängig validiert; der Holdout nur als Regression:
[Bericht § 9](docs/ENTWICKLUNG_NEXTGEN.md#9-qualitätsphase-4-25112026-open-source-vergleich-adressauflösung-achsen).
Fünf Open-Source-Projekte wurden im Quelltext verglichen; kein Code übernommen
([Quellen und Lizenzen](docs/OPEN_SOURCE_RECOGNITION_RESEARCH.md)).

- **Code-belegte Achsen (TriCore, experimentell):** Liest eine erkannte Interpolationsroutine einen Kopf als Achse,
  gilt er auch mit wiederholten Stützstellen am Ende oder ganz ohne Bedatung (alle gleich) als Achse – nur wenn
  dieselbe Routine an mindestens 5 streng lesbaren Aufrufen zu mindestens 90 % dieselbe Breite bzw. denselben
  Datensatzaufbau zeigt. Die Werte wählen die Breite nie; der Fund nennt den Grund (Schalter `CODE_AXES`).
  Entwicklungsdaten: exakte 2D-Kennfelder 32 058 → 35 159 (MEVD17.2 +1 767, MSD80 +1 334), 0 verloren; überwiegend
  nicht bedatete Kennfelder.
- **Vorabsuchen derselben Routine:** Ein Tabellenaufruf ohne benannte Achsen übernimmt die einzigen zwei
  verschiedenen Achsensuchen derselben Routine davor (kein Rücksprung dazwischen); sonst bleibt er offen. Solche
  Achsen verdrängen keine anderen Funde (Schalter `PRE_FUNCTION`). Allein +50 exakte Kennfelder (MSD80).
- **Mehr „?“ statt stiller Fehlbreite:** 16-Bit-Datensatzachsen, deren Bytes auch einzeln steigen, und Kennlinien,
  hinter deren 8-Bit-Lesart ebenfalls ein Datensatzkopf beginnt, tragen jetzt „Wertebreite offen“
  (`WIDTH_BOTH_OPEN`). Unmarkierte falsche Breiten exakter 1D-Funde 85 → 46, ohne zusätzliches „?“ an richtigen
  Breiten. Die 8-Bit-Lesung solcher Kennlinien ist ein ausgeschaltetes Experiment
  (`CURVE_U8_BY_HEAD`).
- **Kennlinien-Datensätze widerlegen Datenmuster-Funde:** Liegt der Kopf eines verketteten Kennlinien-Datensatzes
  innerhalb eines reinen Datenmuster-Fundes, wird dieser verworfen (Schalter `CURVE_HEADS_REFUTE_PITCH`).
  Entwicklungsdaten: Verwechslungen 5 113 → 4 469, exakte Kennlinien und Achsen +4 553, nichts verloren.
- **Endstand Qualitätsphase 4 (Entwicklungsdaten):** exakte 2D-Kennfelder 32 058 → 35 226, Verwechslungen 5 113 →
  4 478, 0 exakte Kennfelder verloren; exakte 1D-Funde +9 907, 35 verloren (Ursachen im Bericht). Holdout nur als
  Regression: 52 701 → 56 543 exakt, 0 verloren.
- **Nicht bedatete gemeinsame Achsen markiert:** Lesen alle Nutzer eines gemeinsamen Achsobjekts gleiche
  Stützstellen, weist die Detailansicht darauf hin, dass wertgleiche Kopien an anderen Adressen möglich sind.
  Entwicklungsdaten (MSD80): 34 falsch zusammengelegte Achsobjekte, vorher 0 – Kehrseite der zusätzlich gefundenen
  Achsen, überwiegend nicht bedatet.
- **Testbericht für Tester überarbeitet:** geführter Ablauf `--assistent` (drei Fragen, Vorschau, Speichern nur nach
  „ja“), geprüfte Linienangabe (keine Software-/Fahrgestellnummern, Adressen, Dateinamen), Gesamtzahlen standardmäßig
  gerundet, Fehlermeldungen ohne Pfade, strengere Prüfung des Exports; Format `ecu-studio-tester-report/2`. Kein
  Netzwerkzugriff. Anleitungen: [englisch](docs/BETA_TESTER_GUIDE.md), [deutsch](docs/BETA_TESTER_ANLEITUNG.md).

### Qualitätsphase 3 (24.11.2026, nicht veröffentlicht)

Zahlen aus Entwicklungsdaten, nicht unabhängig validiert: [Bericht § 8](docs/ENTWICKLUNG_NEXTGEN.md#8-qualitätsphase-3-24112026-zuverlässige-funktionsidentifikation-und-achsenerkennung).

- **„Funktion unbekannt“ statt eines fernen Namens:** Ein Funktionsvorschlag, der nur auf einer Belegfamilie beruht,
  muss unter den nächstgelegenen Kennfeldern mit bekannter Funktion vorkommen; sonst bleibt die Funktion unbekannt,
  und die Detailansicht nennt die zurückgehaltene Funktion, den Grund und den fehlenden Beleg (Schalter
  `LOCAL_CHECK`). Entwicklungsdaten, 10 % Anker: falsche Namen MEVD17.2 983 → 288 bei nahezu gleicher Zahl richtiger (10 482 → 10 474); MSD80 2 370 → 1 143, dafür 17 % weniger richtige Namen. Eine Achse, deren Nutzer sich über die Punktzahl uneinig sind, stimmt nicht mehr ab.
- **Achsenreferenzen:** Modell Kennfeld → Achsenreferenz → gespeichertes Achsenobjekt mit Status „gespeichert“,
  „fest“ oder „ungeklärt“, Quelle, TriCore-Adressaliasen und Widersprüchen (`core/axis_refs.py`). Gemeinsam heißt
  gleiche Speicheradresse; gleiche Werte allein verbinden nichts.
- **Prüfhilfen:** Filter „Gemeinsame Achse“, „Achsenreferenz ungeklärt“, „Funktion unbekannt“, „Funktion vermutet“,
  „Widersprüchliche Funktionsbelege“. Detailansicht mit Achsen (Adresse, Quelle, gemeinsame Nutzer, Widersprüche);
  Funktionsgraph mit Achsenreferenzen, widersprüchlichen und zurückgehaltenen Funktionen; jeder nicht bestätigte Name
  trägt „nicht bestätigt“.
- **„?“ bei Byte-Reihenfolge und Wertebreite von Achsen und Kennlinien:** 16-Bit-Achsen, die gegen die Mehrheit der
  Datensätze gelesen wurden, obwohl beide Lesarten steigen, und Kennlinienwerte ohne Datensatz direkt dahinter tragen
  jetzt ein „?“ (Schalter `ENDIAN_AXES_OPEN`, `CURVE_WIDTH_OPEN`). Entwicklungsdaten: falsche Byte-Reihenfolgen exakter
  1D-Funde vorher 0, jetzt alle markiert; falsche Breiten 1 448 von 1 533 markiert. Werte, Adressen, Formen und Typen
  bleiben unverändert.
- **Werkzeug für Tester:** `tools/tester_report.py` misst lokal mit eigener Datei und Definition und exportiert nur
  Zählwerte – erst nach vollständiger Vorschau und mit einem an den Inhalt gebundenen Zustimmungscode.
- **Benchmark:** `tools/function_benchmark.py` zählt „korrekt zurückgehalten“ und gibt Präzision und Abdeckung aus.

### Qualitätsphase 2 (22.11.2026, nicht veröffentlicht)

- **Datenfluss um TriCore-Interpolationsaufrufe (experimentell):** begrenzte Analyse (32 Befehle zurück, 24 vor)
  ermittelt die Eingangsgrößen (d4/d5) und den Speicherort des Ergebnisses (d2). Was nicht sicher verfolgt werden
  kann, bleibt offen und nennt den Grund (Sprungziel, Aufruf dazwischen, Wert aus dem Stapel, Fenster erschöpft …).
  Prozessorunabhängiges Modell `core/code_flow.py`, TriCore-Schicht `core/tricore_flow.py`; keine PowerPC/C16x-Unterstützung
  behauptet.
- **Beziehungen aus dem Programmcode:** gleiche aufrufende Routine, Ergebnis in derselben Variablen, Ergebnis fließt in
  die andere Tabelle; jede mit Art, Quell- und Zieladresse, Beleg, Verfahren und offenem Punkt. „Gleiche
  Eingangsgröße“ wird angezeigt, stimmt aber nie für eine Funktion (gemeinsamer Betriebspunkt, keine gemeinsame
  Funktion). Funktionsgraph: Abschnitte „Beziehungen aus dem Programmcode“, „Nicht eindeutig bestimmt“ und
  „Funktionsgruppen ohne Namen“ („Unbekannte Funktionsgruppe N“, nur Struktur oder Programmcode, bekannte Funktionen nur
  aus Definitionen, Widersprüche genannt).
- **Funktionsstatus:** „Stark gestützt“ braucht zwei unabhängige Belegfamilien (Achse, Speicherlage, Programmcode);
  mehrere Code-Beziehungen zählen als eine.
- **Weniger falsche Funktionszuordnungen:** Ein direkter Nachbar stimmt nur noch, wenn Tabellen derselben Funktion die
  Tabelle auf beiden Seiten einschließen (Schalter `NEIGHBOUR_BOTH_SIDES`). Entwicklungsdaten, ganze Funktionen
  verdeckt: falsche Zuordnungen MSD80 86 108 → 7 857, MEVD17.2 19 212 → 779; dafür bleiben mehr Tabellen „Unbekannt“.
  „Ergebnis fließt in die andere Tabelle“ wird angezeigt, stimmt aber nicht ab (Schutzregel).
- **Namensübertragung nur zwischen Schwesterständen:** Decken die gemeinsamen Anker weniger als 0,5 % der Fenster ab,
  wird nichts übertragen und der Grund genannt (Schalter `MIN_ANCHOR_SHARE`). Entwicklungsdaten: zwischen
  Steuergerätefamilien waren alle 24 prüfbaren Funktionszuordnungen falsch, jetzt 0 Übertragungen.
- **Datentyp-Status getrennt nach Herkunft:** „codebelegt“ (Ladebefehle), „wertgleich“ (beide Lesarten ergeben dieselben
  Zahlen – kein Beleg für den Typ), „abgeleitet“, „alternativ“, „unbestimmt“; Widersprüche (Ladebefehle uneinig,
  Byte-Reihenfolge offen, Konflikt Erkennung/Definition) werden genannt. Übertragene Namen, XDF-Vorschau,
  Referenzsignaturen und manuell gewählte Rohdaten galten bisher als „bestätigt“ und sind jetzt „abgeleitet“ bzw.
  „unbestimmt“; ihre Umrechnung bleibt Rohwert.
- **Reihung unabhängig von der Eingabereihenfolge:** Bei exaktem Gleichstand (gleiche Stärke, Lage und Größe) entschied
  bisher die Reihenfolge der Kandidaten (u16/s16 mit gleichen Werten); jetzt Typ und Form, vorzeichenlos zuerst. Eine Alternative mit eigenem
  Beleg, die eine Überschneidung verliert, wird beim Gewinner genannt statt still verworfen.
- **Qt-Abbau:** Verzögerte Aufrufe und Signale der Checksummenprüfung eines bereits gelöschten Hauptfensters greifen auf
  nichts mehr zu (vorher „QLabel already deleted“ am Ende des Testlaufs). Die Fensterbereinigung des Testlaufs bleibt.
- **Werkzeug:** `tools/function_benchmark.py` (Funktionsebene unter harten Aufteilungen: Anker-Anteile 50 … 0 %,
  Speicherblöcke, ganze Funktionen; Zählung richtig/falsch/unbekannt mit auswertbarer Gesamtzahl).

## 1.21.0-rc1 (20.11.2026) – Release Candidate (Vorabversion)

Erste Vorabversion (Release Candidate) von 1.21.0 für Praxistests, nicht für den produktiven Einsatz. Alle
automatisch erkannten Kennfelder bleiben **ungeprüfte Vorschläge**; wo ein Datentyp nicht belegt ist, steht ein
„?“ mit Grund. Messwerte stehen bewusst nur im [Entwicklungsbericht](docs/ENTWICKLUNG_1.21.0.md): Sie stammen aus
privaten Referenzdaten eines Datengebers und sind seit der ersten Holdout-Messung nicht mehr unabhängig bestätigt.
Alle Einzelheiten: Abschnitt „1.21.0“ unten und [Release Notes](docs/RELEASE_NOTES_1.21.0-rc1.md).

- **Kennfelderkennung ohne Definition:** TriCore-Tabellen an Interpolationsroutinen (auch bei verlagerter
  Kalibrierung), Zeigertripel, Achssuche mit unbelegten Achsen; Datensätze mit gemischten Achsbreiten,
  vorzeichenbehafteten Bytes und Wertebreite aus der Datensatzgrenze; weniger Fehlfunde aus bloßen Datenmustern.
  Die TriCore-Codeerkennung ist experimentell.
- **Datentyp mit „?“:** offene Wertebreite, offenes Vorzeichen und unbelegte Byte-Reihenfolge werden genannt, nicht
  still entschieden. Ein TriCore-Vorzeichen gilt nur als belegt, wenn alle Tabellen-Ladebefehle der Routine in
  Breite und Vorzeichen übereinstimmen.
- **Prüfhilfen:** Filter „Datentyp nicht belegt (?)“ und „Überschneidet andere Einträge“, fehlender Beleg je offener
  Frage, dieselben Bytes in jeder offenen Lesart, Prüfliste nach Prüfgrund, gelber Preflight-Befund für Änderungen
  in ungeprüften Vorschlägen. Keine automatische Flashfreigabe.
- **Updates:** Der stabile Kanal bietet nie eine Vorabversion an. Neu: **Einstellungen → Testkanal: Vorabversionen
  (Release Candidates) anbieten …** (mit Rückfrage). Versionsschema `X.Y.Z-rcN`, Windows-Dateiversion `X.Y.Z.N`.
- **Release-Workflow:** Ein Release Candidate wird nur als GitHub-Pre-Release veröffentlicht, nie als „Latest“;
  vorher Entwurf und Prüfung, danach Vergleich aller anderen Releases. Negativtests für falsche Versionierung oder
  fehlende Pre-release-Markierung.
- **Isolierung:** Tests, GUI-Smoke und Selbsttest arbeiten mit eigenen Einstellungsprofilen und ändern die echte
  Registry nicht.
- **Englische Oberfläche:** Prüfliste, Detailansicht, Preflight-Bericht und Markierungen der Kennfeldliste sind
  übersetzt.
- **Installation:** Von 1.20.1 aus über den Installer oder das ZIP dieses Releases; 1.20.1 hat keinen Testkanal.
- **Grenzen:** keine neue unabhängige Validierung; MEVD17.2.3-Vollflashs mit Fehlzuordnungen; MSV90-Byte-Reihenfolge
  und -Vorzeichen nicht immer sicher (dann „?“); viele Datentypen ungeprüft; Checksummen nur teilweise, keine
  allgemein vertrauenswürdige OEM-Signaturvalidierung; kein Training mit den privaten Daten des Datengebers.
  Testversion, keine Empfehlung für produktive Fahrzeugkalibrierungen.

## 1.21.0 (stabile Version geplant, nicht veröffentlicht; Inhalt als Vorabversion 1.21.0-rc1 veröffentlicht)

Bessere Kennfelderkennung ohne Definition, gemessen an privaten Referenzdaten (A2L + HEX) eines Datengebers.
Die Daten bleiben lokal; öffentlich sind nur zusammengefasste Zahlen. Entwicklung und Holdout wurden vor der Arbeit
nach Steuergerätelinien getrennt. Bericht: [ENTWICKLUNG_1.21.0.md](docs/ENTWICKLUNG_1.21.0.md). Kein Modelltraining.

**Kennfelderkennung (alles weiter ungeprüft und als Strukturhinweis gekennzeichnet)**

- **Kalibrierung außerhalb des Abbilds:** TriCore-Entwicklungsstände, deren Code den Datenbereich an einer anderen
  Flash-Adresse erwartet (z. B. 0xA0800000), werden über Achsköpfe und Datensätze platziert. Zwei unabhängige
  Belege müssen übereinstimmen; mehrdeutige Lagen werden verworfen.
- **Zeigertripel:** Tabellen, die der Code über Deskriptor-Arrays (Daten, X-Achse, Y-Achse) im Speicher übergibt,
  werden mit eigener Herkunftsangabe gemeldet. Nur in Arrays aus 12-Byte-Einträgen mit lesbaren Achsen.
- **Achssuche mit unbelegten Achsen:** Achsen, deren Stützstellen alle gleich sind, zählen bei der Rollenerkennung
  der Achssuch-Routinen mit, aber nur bei Routinen, die auch echte Achsen lesen.
- **Datensätze:** gemischte Achsbreiten (8/16 Bit), vorzeichenbehaftete Bytes, Wertebreite aus dem Abstand zum
  nächsten Datensatzkopf, eine Byte-Reihenfolge je Abbild (Mehrheit der Datensätze mit 16-Bit-Zählern/Achsen).
  Höchstzahl der Datensatzköpfe 1000 → 2000.
- **Vorzeichen:** Wo der Code es nicht festlegt, gilt die Lesart ohne Überlauf zwischen Nachbarzellen; bei Gleichstand
  bleibt es vorzeichenlos. Als ungeprüft gekennzeichnet.
- **Weniger Fehlfunde:** Glatte Zeilenabstands-Läufe, in denen der Programmcode einzelne Objekte adressiert, werden
  verworfen.
- **Namensübertragung zwischen Softwareständen:** Flache Blöcke (Nullen, ein Wert) werden nur noch übertragen, wenn
  beide Nachbaranker dieselbe Verschiebung zeigen oder die angrenzenden Bytes übereinstimmen.
- **Wertebreite aus der Datensatzgrenze:** Eine 16-Bit-Lesart, hinter der kein Datensatz beginnt, während hinter der
  8-Bit-Lesart gleicher Form der nächste Datensatz (Anzahl + steigende Achse) anfängt, wird als Byte-Tabelle gemeldet.
  Gekennzeichnet als „Wertebreite nur aus dem Datensatzaufbau abgeleitet“. Seit Runde 3 zählt nur ein Datensatz auf
  derselben Adressparität wie der eigene Kopf, und nur ein starker Beleg (2D-Datensatz oder eine Datensatzkette, die
  weitergeht) stellt die Breite um. Ein einzelner Kennlinien-Datensatz lässt die 16-Bit-Lesart stehen und markiert die
  Breite als offen („Wertebreite nicht belegt“, auch in der Prüfliste).
- **Widersprochene Datenmuster:** Glätte-Kandidaten (Zeilenabstand), in deren Bereich ein angenommener Datensatzkopf
  liegt, und rein vorzeichenbehaftete Glätte-Lesarten werden verworfen. Datensatzbelege gehen vor bloßen Mustern.
  Entwicklungsdaten: Verwechslungen 7 878 → 5 316, exakte Funde +940.
- **Datensatzkopf gegen Code-Beleg:** Ein Datensatzkopf verwirft eine Glätte-Lesart nur noch, wenn kein Kennfeld
  aus dem Programmcode seinen Datensatz mit anderem Start überdeckt. Ein so widersprochener Kopf ist unbestätigt.
  Behebt die MS43-Regression aus Runde 3 (196 → 197 exakt); Entwicklungsdaten, MS42, MSD80 und Negativbestand
  unverändert.
- **16-Bit-Felder im Datensatz ausgerichtet:** Auch wo ein Abbild zu wenige Datensätze für eine eigene Ausrichtung
  hat, liegen 16-Bit-Achsen und -Werte eines Datensatzes in geradem Abstand zu dessen Kopf. Auf offener Firmware ohne
  Kennfelder (Negativbestand) waren solche Lesarten die einzigen neuen Strukturfunde.
- **16-Bit-Felder auf geraden Adressen:** Ist die Ausrichtung eines Abbilds durch genügend Datensätze mit 16-Bit-Zählern
  oder -Achsen eindeutig, werden 16-Bit-Lesarten auf der anderen Adressparität verworfen.
- **Byte-Reihenfolge (vorbereitet, aus):** Datensätze mit 8-Bit-Zählern und kleinen 16-Bit-Achsen, die in beiden
  Byte-Reihenfolgen steigen, können von der Abstimmung ausgenommen werden. Ohne messbare Wirkung auf den
  Entwicklungsdaten und daher nicht eingeschaltet.
- **Unentschiedene Byte-Reihenfolge sichtbar:** Sind sich die Datensätze eines Abbilds uneinig und entscheidet keine
  Mehrheit, behielt bisher jeder 16-Bit-Datensatz still die Reihenfolge seiner eigenen Lesart. Jetzt steht dort
  „Byte-Reihenfolge nicht belegt“ („?“, Prüflistengrund), außer der Datensatz legt sie mit eigenen 16-Bit-Zählern
  selbst fest. Keine Schwelle geändert, kein Fund verändert.

**Anzeige**

- Datentyp mit „?“, wenn er nicht belegt ist (Vorzeichen offen, nur aus der Glätte geschätzt oder Wertebreite nur aus
  dem Datensatzaufbau). Der Grund steht im Tooltip und in der Detailansicht.
- Vorzeichen von Datensatz-Tabellen: Kein Code legt es fest. Ist das oberste Bit gesetzt, bleibt die andere Lesart
  als Alternative stehen („?“, Prüflistengrund), auch wenn die Lesart ohne Überlauf eine Seite bevorzugt oder eine
  flache Tabelle gar nichts entscheidet. Entwicklungsdaten: falsche Datentypen ohne „?“ 235 → 0; 41 % der exakten
  Funde tragen ein „?“.
- Übertragene Namen sind als „Name übertragen (ungeprüft)“ markiert.
- Die Detailansicht nennt alle Einträge, die sich Bytes mit dem gewählten Kennfeld teilen, mit ihrem Status
  (ungeprüfter Vorschlag oder Definition/geprüft).
- **Prüfhilfen für unbelegte Datentypen:**
  - Kennfeldliste: Filter „Datentyp nicht belegt (?)“ und „Überschneidet andere Einträge“. Von dir geprüfte
    Einträge stehen fett (zusätzlich zum ✓).
  - Detailansicht: alle offenen Fragen zum Datentyp gleichzeitig (Wertebreite, Vorzeichen, Byte-Reihenfolge), je
    Frage der fehlende Beleg (z. B. „Programmcode, der die Werte vorzeichenbehaftet liest, oder eine Definition“)
    und dieselben Bytes in jeder offenen Lesart als Rohwerte (min … max), die gewählte markiert. Keine Bewertung,
    keine Wahrscheinlichkeit.
  - Prüfliste: Filter nach Prüfgrund (Widerspruch, Datentyp nicht belegt, Achsen, Überschneidung, nur Datenmuster,
    experimentell), Spalte „Fehlender Beleg“, Überschneidungen und unbelegte Byte-Reihenfolge als eigene Gründe.
    Die Reihenfolge bleibt eine Zählung der Gründe, keine Wahrscheinlichkeit.

**Prüfung vor dem Speichern/Flashen**

- Jede Änderung in einem ungeprüften Kennfeldvorschlag (automatisch erkannt oder Name übertragen), die keine
  Definition oder geprüftes Kennfeld abdeckt, erzeugt einen gelben Befund „Änderung in ungeprüftem Kennfeldvorschlag“.
  Vorschläge gelten nie als geprüfte Grundlage für Änderungen oder eine Flashfreigabe. Bisher gab es diesen Hinweis
  nur im vermuteten Programmcode, und nur für automatische Kandidaten.

**Geschwindigkeit**

- TriCore-Codeanalyse: Der Durchlauf besucht nur Befehle, die den verfolgten Zustand ändern (Sprungziele werden in
  Adressreihenfolge zusammengeführt, Ergebnis bitgleich). Speicherbefehle werden zwischen den Durchläufen
  wiederverwendet, und die Suche nach verschobenen Kalibrierbereichen prüft nur Bytes, die eine Anzahl sein können.
- Achs- und Datensatzprüfung verwirft Kandidaten, deren erste zwei Werte nicht steigen, bevor das ganze Array gelesen
  wird (ergebnisgleich).

**Identifikation**

- EPK-Projektname verfeinert eine Plattformfamilie, wenn er genau eine Klartextfamilie nennt (z. B. MED17 → MEVD17.2).
- Siemens-Datensatzname (`CA…….DAT`) wird als Software-Merkmal angezeigt. Die Familie bleibt ohne Klartext unbekannt.

**A2L**

- Objekte mit verdoppelten Anführungszeichen in Zeichenketten gehen nicht mehr verloren; VAL_BLK mit `NUMBER` hat die
  richtige Größe. Label-Lexikon wird einmal statt je Objekt normalisiert (schneller).

**Einstellungen, Selbsttest und Tests (Registry)**

- **Selbsttest nach einem Update behält das Fensterlayout:** Der Selbsttest, den der Updater nach dem Installieren
  startet, öffnete das Hauptfenster mit den echten Einstellungen. Beim Schließen speicherte es das Layout des
  unsichtbaren Prüffensters und ersetzte so nach jedem Update Fensterposition und Dock-Anordnung des Nutzers. Der
  Selbsttest arbeitet jetzt mit eigenen, danach gelöschten Einstellungen und ohne Update-Suche.
- **Einstellungsort an einer Stelle** (`app_settings`): Registry für das installierte Programm wie bisher;
  `ECU_STUDIO_SETTINGS_DIR` leitet in eine INI-Datei um, auch für Prozesse, die ein Test startet.
  `ECU_STUDIO_TEST_PROFILE` (vom Testlauf gesetzt) verweigert ohne Umleitung jeden Zugriff auf die echten
  Einstellungen, statt auf die Registry zurückzufallen.
- **Testlauf isoliert und überwacht:** eigener Einstellungsordner je Test und je Lauf (am Ende gelöscht, auch nach
  Fehlern), keine Update-Suche, keine sichtbaren Fenster. Vor jedem Test wird die Umleitung geprüft; ist sie nicht
  nachweisbar, wird der Test übersprungen. Die Registry-Schlüssel des installierten Programms werden nur gelesen,
  vor dem Lauf und nach jedem Test; eine Änderung lässt den Lauf fehlschlagen und nennt den Test.
- **Deinstallationseintrag:** Im Testprofil schreibt das Programm den Eintrag in „Apps & Features“ nie
  (Abgleich übersprungen, Schreibfunktion verweigert). Ein statischer Test erlaubt Registry-Schreibzugriffe nur an
  dieser einen Stelle.
- **Updater im Testlauf:** `updater.ps1` lässt im Testprofil den echten Eintrag in „Apps & Features“ unberührt, auch
  wenn er ausdrücklich übergeben wird. Bisher schützte ihn nur der Vergleich des Installationsordners; Tests mit
  eigenem Wegwerf-Schlüssel laufen unverändert.
- **Aufräumen und Abbruch:** Die Einstellungsdatei eines Tests wird nach dem Test gelöscht, auch nach einem Fehler.
  Laufordner abgebrochener Läufe (älter als 6 Stunden) räumt der nächste Lauf weg. Getestet mit einem verschachtelten
  Testlauf, der Einstellungen schreibt, fehlschlägt und abgebrochen wird, sowie mit einem nicht anlegbaren
  Einstellungsordner (Fehler statt Rückfall auf die Registry).

**Grenzen**

- Ghidra und REA wurden nur extern zur Analyse benutzt; sie sind weder Teil des Programms noch Abhängigkeit.
- Kein Modell trainiert: Nutzungsrechte der Referenzdaten für Training sind nicht geklärt.
- Weitere Grenzen und alle Zahlen: [ENTWICKLUNG_1.21.0.md](docs/ENTWICKLUNG_1.21.0.md).

## 1.20.1 (14.11.2026)

Behebt Rückstände nach Deinstallationen, die auf ein In-App-Update folgen (A5), und prüft weitere ME7-Prüfsummen –
nur als Prüfung, ohne Korrektur. Keine untersuchte Originaldatei erreicht eine vollständige Checksummenabdeckung;
es gibt keine Flashfreigabe. Release Notes Deutsch/Englisch: [RELEASE_NOTES_1.20.1.md](docs/RELEASE_NOTES_1.20.1.md).

**Installation und Update (A5: Rückstände nach In-App-Update und Deinstallation)**

- **Deinstallation nach Inventar:** Der Deinstaller entfernt zusätzlich genau die Programmdateien, die laut
  `RUNTIME_INVENTORY.json` ausgeliefert wurden, innerhalb des Programmordners liegen und unverändert sind (SHA-256).
  Eigene, unbekannte und veränderte Dateien sowie Verknüpfungen und Junctions bleiben stehen und werden im
  Deinstallationsprotokoll genannt. Keine pauschale Löschregel.
- **Installer-Installationen werden per Installer aktualisiert:** „Jetzt nach Updates suchen“ lädt bei einer
  Installation mit Installer den geprüften `ECU-Studio-AI-<version>-setup.exe` (SHA-256 aus dem Release) und führt
  ihn mit Sicherung und automatischem Zurücksetzen aus. Portable ZIP-Kopien behalten den bisherigen Weg.
- **Apps & Features** zeigt nach jedem Update die tatsächlich installierte Version.
- **Update-Sicherung ohne pauschale Löschregel:** Bis 1.20.0 löschte der Deinstaller `ECU-Studio-AI.backup` und
  `ECU-Studio-AI.update-staging` neben dem Programmordner vollständig (`[UninstallDelete]`, `filesandordirs`), auch
  eine dort liegende einzige Kopie einer veränderten oder eigenen Datei. Ab 1.20.1 gibt es keine
  `[UninstallDelete]`-Regel mehr. Beide Ordner werden vor dem Programmordner Datei für Datei bereinigt
  (`uninstall_cleanup.ps1 -Mode Leftover`). Entfernt werden nur unveränderte Inventardateien, byte-gleiche Kopien von
  Dateien im Programmordner und Deinstallationsprogramm/-protokoll dieser Anwendung (AppId geprüft). Alles andere
  bleibt erhalten; Junctions werden nicht verfolgt. Weil Inno Setup die alten Regeln im `unins000.dat` bestehender
  Installationen behält und nach dem Code ausführt, werden beide Ordner vorher in `….erhalten` umbenannt; die alten
  Regeln finden dann nichts mehr (in der Installer-QA, Modus Repair, gemessen). Scheitert eine Umbenennung (z. B.
  Datei darin geöffnet), bricht die Deinstallation ab, bevor sie etwas entfernt; eine bereits erfolgte Umbenennung
  wird zurückgenommen. Erzwungen geprüft im Release-Workflow und in der Installer-QA (Modus Blocked).
- **Updater ohne pauschales Löschen:** Bis 1.20.0 löschte der Updater (`updater.ps1`) eine vorhandene
  `ECU-Studio-AI.backup`, `ECU-Studio-AI.update-staging`, `ECU-Studio-AI.update-failed` und
  `ECU-Studio-AI.restore-swap` vollständig, bevor er sie neu anlegte. Ab 1.20.1 wird kein bereits vorhandener Ordner
  mehr als Ganzes gelöscht:
  - Sicherung und Staging werden in einen freien Namen `….erhalten[-N]` umbenannt. Nach einem Fehler oder Rollback
    werden sie zurückbenannt. Nach Erfolg werden sie mit denselben Regeln wie beim Deinstallieren Datei für Datei
    bereinigt (`uninstall_cleanup.ps1 -Mode Leftover`, vorher per SHA-256 gegen das Inventar geprüft). Eigene und
    veränderte Dateien bleiben in `….erhalten`.
  - Die gescheiterte neue Version eines Rollbacks kommt in einen freien Ordner `….update-failed[-N]` und wird gegen
    die wiederhergestellte Installation ebenso Datei für Datei bereinigt. Vorhandene `.update-failed`- und
    `.restore-swap`-Ordner werden nie wiederverwendet oder entfernt.
  - Ganz entfernt werden nur Ordner, die derselbe Lauf selbst angelegt hat (entpacktes Update, unvollständige
    Sicherungskopie). Verknüpfungen und Junctions werden dabei nicht verfolgt.
  - Lässt sich eine vorhandene Sicherung nicht umbenennen (z. B. Datei darin geöffnet), bricht das Update ab, bevor
    es etwas verändert (Exit 2).
  - Geprüft unter anderem für Installer- und ZIP-Weg, vorhandene Sicherung, gesperrte Datei und Rollback.
- **Grenze:** Das In-App-Update **von 1.20.0** auf 1.20.1 führt noch der Updater von 1.20.0 aus. Er ersetzt eine
  bereits vorhandene `ECU-Studio-AI.backup` vollständig. Liegen dort eigene oder veränderte Dateien, installiere
  1.20.1 stattdessen mit dem Installer `ECU-Studio-AI-1.20.1-setup.exe`; er fasst die Sicherung nicht an. Ab 1.20.1
  gilt der neue Updater.
- **Grenze:** Updates, die noch der Updater von 1.20.0 oder älter ausführt (auch 1.20.0 → 1.20.1), laufen über den
  alten Weg und behalten den alten Deinstaller. Er lässt nach einer Deinstallation drei neue Dateien zurück:
  `_internal\app\ecu_studio\core\firmware_signatures.py`, `_internal\app\ecu_studio\core\me7_checksums.py` und
  `_internal\uninstall_cleanup.ps1`. Abhilfe ist eine Reparaturinstallation: den Installer
  `ECU-Studio-AI-1.20.1-setup.exe` einmal über die Installation ausführen (nach einer Deinstallation: ausführen und
  erneut deinstallieren). Das nächste Update durch 1.20.1 oder neuer behebt es ebenfalls. Den Programmordner nicht als
  Ganzes von Hand löschen. Nachweis auf Windows Server 2022 und 2025:
  [Release-Checkliste 1.20.0, A5](docs/RELEASE_CHECKLIST_1.20.0.md#a5-befund-rückstand-nach-in-app-update-und-deinstallation).

**Checksummen & Integrität**

- **Weitere ME7-Prüfsummen, nur Prüfung:** ROMSYS (Startup, Parameterseite, Programmseiten), CRC-Tabelle,
  Hauptdaten-Prüfsumme und Hauptprogramm-Prüfsumme. Eigene Umsetzung nach dem quelloffenen ME7Sum. Am Original
  gemessen (ME7.5: alle Werte reproduziert), nicht unabhängig validiert. Keine Korrektur; der Status bleibt
  „Unvollständige Prüfung“. Hauptdaten-CRC32 und indirekte CRC-Blöcke bleiben als ungeprüft ausgewiesen.
- **Korrektur verweigert, wenn sie Stimmendes verfälschen würde:** Die Vorschau rechnet das Ergebnis vorab nach.
  Würde eine Korrektur eine bisher stimmende Prüfsumme falsch machen, wird sie mit Begründung verweigert.
- **Ehrlicher Status nach Korrektur:** Bleiben nicht korrigierbare Prüfsummen falsch, warnt die Vorschau. Die Datei
  bleibt danach „Unterstützt und ungültig“ statt „unvollständig“.
- **Signaturstatus getrennt und streng:** Herstellersignaturen in der Firmware haben sechs Status: gültig, ungültig,
  Struktur erkannt, erwartet, nicht unterstützt, unbekannt. „Gültig“ und „ungültig“ gibt es nur nach einer echten
  kryptographischen Prüfung (Ed25519 oder RSA-PKCS#1 v1.5/SHA-256) mit einem Schlüssel aus einem ausdrücklich
  angegebenen Vertrauensspeicher, nie mit einem Schlüssel aus der Datei. Getrennt von Authenticode und
  GitHub-Attestations. Signaturen werden nur geprüft, nie erzeugt, verändert oder entfernt. Für keine Familie ist
  bisher eine Signatur lokalisiert oder ein OEM-Schlüssel vorhanden; belegt ist die Architektur mit synthetischen
  Testschlüsseln.
- Details: [Checksummen und Integrität](docs/CHECKSUMMEN.md).

**Release und Tests**

- **Sichererer Release-Workflow:** Titel immer „ECU Studio AI vX.Y.Z“, Release-Text auf Deutsch und Englisch,
  Versionsprüfung von EXE, ZIP und Installer, Installer-, Update- und Deinstallationstest auf Windows Server 2022 und
  2025, Prüfung von Assets und SHA-256 vor und nach dem Veröffentlichen, Herkunftsnachweis, Firmware-Guard und
  Modellsperre. Probeläufe (`release-dry-run/**`) veröffentlichen nie.
- **Kennfelderkennung unverändert:** 15 reale Vergleichspaare, 14 synthetische Fälle und der Negativ-Benchmark ohne
  Unterschied zu 1.20.0.


## 1.20.0 (11.11.2026)

Erste validierte Ausbaustufe eines gemeinsamen Checksummen- und Integritätssystems. Keine untersuchte Originaldatei
erreicht eine vollständige Checksummenabdeckung, und es gibt keine Flashfreigabe. Eine korrigierte Datei ist nicht
automatisch flashbereit. Release Notes Deutsch/Englisch: [RELEASE_NOTES_1.20.0.md](docs/RELEASE_NOTES_1.20.0.md).
Bestandsaufnahme, Nachweise und Grenzen: [Checksummen und Integrität](docs/CHECKSUMMEN.md). Prüfnachweise:
[Release-Checkliste 1.20.0](docs/RELEASE_CHECKLIST_1.20.0.md).

**Checksummen & Integrität**

- **Fünf Status:** Unterstützt und gültig, Unterstützt und ungültig, Unvollständige Prüfung, Nicht unterstützt,
  Unbekannt. Ein generisches Verfahren, das zufällig passt, macht eine Datei nie gültig.
- **Automatische Prüfung** ausgewählter Checksummen nach dem Öffnen und nach Bearbeitungen, im Hintergrund mit
  Fortschritt und Abbrechen.
- **Bosch-Multipoint (ME7.x, ME9, MED9) unabhängig belegt:** 199 von 199 Herstellerwerten in drei unveränderten
  Originalen reproduziert. Das Verfahren stimmt mit dem quelloffenen ME7Sum überein. Die Korrektur stellt beschädigte
  Felder bitgenau auf die Herstellerbytes zurück. Weitere ME7-Prüfsummen und Signaturen bleiben ungeprüft, der Status
  bleibt deshalb „Unvollständige Prüfung“.
- **Bereits veränderte Dateien:** Tabelleneinträge, die auf der geöffneten Datei nicht stimmen, gelten als ungültig
  und sind korrigierbar, statt als „unbekannt“ zu verschwinden. Voraussetzung: Die Mehrheit der Einträge der Tabelle
  ist am Original bestätigt.
- **Korrektur nur bei ausreichendem Beleg:** Multipoint-Korrektur nur
  - bei eindeutig identifiziertem ME7, ME9 oder MED9, oder
  - bei starker Strukturbelegung (mindestens 32 am Original bestätigte Einträge, eine Tabelle mit mindestens 16).
    Dann ist der Fall eigens gekennzeichnet.

  Bei einer anders identifizierten Familie oder schwachen Belegen bleibt es bei „nur Prüfung“. Diese Schwellen sind
  eine Sicherheitsentscheidung von ECU Studio AI.
- **Signaturen getrennt:** erwartet, erkannt oder unbekannt, nie „gültig“. Eine Prüfsummenkorrektur ersetzt keine
  Herstellersignatur. Signaturen werden nie verändert.
- **Sichere Korrektur:**
  - Korrekturvorschau mit jedem Byte und ausdrückliche Bestätigung.
  - Unabhängige Nachprüfung vor dem Schreiben: nur dokumentierte Positionen, frische Neuprüfung, zweite Rechnung.
  - In der Sitzung ein Undo-Schritt.
  - Korrigierte Kopie mit Änderungsprotokoll (`.korrektur.json`) und `.bak`, ohne Teilausgabe. Original und Sitzung
    bleiben unverändert.
  - Kopie und Protokoll bleiben immer konsistent: altes Protokoll entfernen, Kopie schreiben und prüfen, Protokoll
    schreiben und prüfen. Jeder Fehler und jeder Abbruch stellt beide Dateien wieder her; eine gescheiterte
    Wiederherstellung wird ausdrücklich gemeldet.
- **Erweiterter Preflight mit getrennten Stufen:**
  - Profil-Prüffelder, bekannte Prüfsummen, Checksummenabdeckung, Signaturen (nie geprüft), Preflight,
    Flashfreigabe (nie).
  - `checksum_verified` bedeutet nur *vollständige* Abdeckung. Ein passendes Teilprofil oder eine unvollständige
    Prüfung ergibt nie einen grünen Preflight.
  - Statusleiste, Exportdialog und Panel zeigen dieselben Stufen.
- **Oberfläche:**
  - Neuer Bereich „Checksummen & Integrität“ mit „Checksummen prüfen“ und „Korrekturvorschau“.
  - Detailbericht mit JSON-Export. Statusanzeige in der Statusleiste.
  - Der Exportdialog zeigt Status und Gründe und bietet bei korrigierbaren Fehlern direkt die Vorschau.
  - Die Flash-Vorprüfung meldet Prüfsummenfehler aller Verfahren.
  - Die vier Einzel-Dialoge (Profil, Tabellen, EDC17, EDC16) sind ersetzt.
  - Die Preflight-Stufen sind auch auf Englisch übersetzt.
- **Schneller:** Die MED17/EDC17-CRC rechnet über zlib (identisches Ergebnis, getestet). Auf einer 2-MiB-Datei sank
  die Zeit von 3,2 s auf unter 0,1 s.
- **Unverändert:** MED17/EDC17 und EDC16 bleiben „am Original gemessen“ (EDC17CP09: 8 von 11 Strukturen bestätigt,
  3 unbestätigt; EDC16C31/C35: je 1 Bereich). Die Korrektur ist ohne signierten OEM-Nachweis gesperrt.
  Kennfelderkennung und Firmware-Guard sind nicht berührt.

**Behobene Fehler**

- **Definitionseditor:** Nach dem Öffnen einer anderen Firmware zeigt der Editor keine Werte der vorherigen Datei
  mehr. Name, Adresse, Größe, Skalierung und Hinweise werden geleert. Bearbeitungsfunktionen sind ohne
  Kennfeldauswahl deaktiviert ([PR #20](https://github.com/PCTestAdmin/ECU-Studio-AI/pull/20)).
- **Scan-Ergebnisse beim Dateiwechsel:** Ein Kennfeldscan oder eine Erkennung, die für eine andere Datei gestartet
  wurde, gelangt nicht mehr in die aktuell geöffnete Datei (PR #20).
- **Isolation der Test-Einstellungen:** Testläufe und der Oberflächentest des Builds schreiben nicht mehr in die
  Einstellungen (Registry) einer installierten ECU-Studio-Version
  ([PR #21](https://github.com/PCTestAdmin/ECU-Studio-AI/pull/21)).

**Tests und Selbsttest**

- **EXE-Selbsttest prüft Checksummen:** `--smoke-test` der gebauten EXE (und der GUI-Smoke-Test) prüft das
  Checksummensystem im echten Fenster: Hintergrundprüfung, Status und Panel; Korrektur, korrigierte Kopie mit
  Protokoll und Undo; getrennte Preflight-Stufen. Dafür wird eine synthetische Datei verwendet, keine Herstellerdaten.
- **Neue Tests:** Preflight-Matrix, Multipoint-Absicherung mit Grenzwerten, Fehlerinjektion beim Speichern
  (`tests/test_integrity_safety.py`), GUI-Abläufe (Abbrechen und Neustart, Wiederöffnen, Export bei unvollständiger
  Abdeckung: `tests/test_integrity_gui_flow.py`), Definitionseditor beim Dateiwechsel
  (`tests/test_definition_editor_file_switch.py`), Einstellungsisolation (`tests/test_settings_isolation.py`) sowie
  weitere lokale Referenztests.
- **Doku:** SHA-256-Präfixe der lokalen Referenzdateien nicht mehr veröffentlicht (Herkunft undokumentiert, für den
  Nachweis nicht nötig).

**Bekannte Einschränkungen**

- Keine vollständige Checksummenabdeckung und keine Flashfreigabe. ME7-, EDC16- und EDC17-Dateien bleiben
  „unvollständig“.
- Checksummen werden nicht für alle Steuergeräte vollständig geprüft. Eine erfolgreiche Teilprüfung (zum Beispiel
  alle Multipoint-Tabellen stimmen) ist keine vollständige Integritätsbestätigung der Datei.
- Signaturen werden nicht kryptografisch geprüft.
- Fehlende ME7-Prüfungen: ROMSYS, CRC-Tabellen, Haupt- und Programmprüfsummen.
- EDC17CP09: 3 von 11 Strukturen unbestätigt; EDC16/EDC17-Korrektur gesperrt.
- Weitere Familien nur eingeschränkt: Siemens/Continental, Bosch MG1/MD1 und alle übrigen ohne Checksummenprüfung
  ([ECU-Unterstützung](docs/ECU_SUPPORT.md)).
- Die TriCore-Codeerkennung bleibt **experimentell**.
- Die EXE ist weiterhin nicht Authenticode-signiert.
- Nach einem In-App-Update und anschließender Deinstallation bleiben Programmdateien zurück, die erst mit der neuen
  Version hinzukamen (1.19.1 → 1.20.0: eine Datei). Benutzerdaten sind nicht betroffen.

## 1.19.1 (08.11.2026)

Zuverlässigere Kennfelderkennung: weniger Fehlfunde aus Programmcode, Text und Zeigertabellen, korrigierte
Zuordnungen, kein bisher exaktes Kennfeld verloren. Messungen und Grenzen:
[Entwicklungsbericht 1.19.1](docs/ENTWICKLUNG_1.19.1.md), Release Notes Deutsch/Englisch:
[RELEASE_NOTES_1.19.1.md](docs/RELEASE_NOTES_1.19.1.md). *Entwicklungsdaten* = an derselben Datei entwickelt und
gemessen, keine unabhängige Bestätigung.

**Kennfelderkennung**

- **Architekturprüfung:** TriCore, C16x, ARM (Cortex-M) und AVR gelten nur als erkannt, wenn zwei unabhängige
  Merkmale übereinstimmen (z. B. Vektortabelle und Befehlsdichte); sonst „unbekannt“. C16x verlangt Trap-Vektortabelle
  und C16x-Befehlsdichte; MS42, MS43 und ME7.5 werden weiter als C16x erkannt.
- **Keine Code-Belege auf fremden Architekturen:** Code-Decoder laufen nur auf der belegten Architektur. Behoben: ein
  falscher C16x-Code-Beleg bei 0x12600 auf drei MED17-Dateien (TriCore) und einer auf einer Zeichenkettenliste einer
  rusEFI-ARM-Firmware.
- **Weniger Fehlfunde auf Text und Zeigertabellen:** Funde, die nahezu vollständig auf Zeichenkettenlisten oder (ARM)
  auf Zeigertabellen und der Vektortabelle liegen, und Datensätze mit Adressen als „Achsen“ werden nicht mehr als
  Kennfeld angeboten. Gemessen auf sieben offenen Firmwareständen ohne Abstimmungsdaten (FOME, rusEFI, Speeduino;
  Entwicklungsdaten): 1795 → 875 Funde, nachweislich falsche 921 → 0, Strukturbelege 294 → 36.
- **Zwei MSD80-Kennfelder wiederhergestellt:** 0x4FB18 (6 × 7 u16) und 0x5604C (6 × 8 u16), in 1.18.2 exakt, in
  1.19.0 verloren. Ursache: Der TriCore-Decoder hielt je Programmstelle nur 8 Registerzustände; seit dem Verfolgen
  bedingter Sprünge fielen dadurch Tabellenadressen weg. Jetzt 32. MSD80 I8A0S 84 → 86 von 99 exakt, Achsen
  74 → 77 richtig (Entwicklungsdaten). Etwa 4 % längere Scanzeit auf MSD80.
- **Falscher HC11-Code-Beleg auf ME7.5 06A906018CG behoben:** Die HC11-/8051-Suche rechnet 16-Bit-Adressen linear in
  Dateipositionen um und lief trotzdem auf Images bis 256 KiB; zufällige Bytes galten als Ladebefehle (Code-Beleg bei
  0x5C6). Sie läuft jetzt nur auf Images bis 64 KiB. Auf 38 lokalen Images ändert sich nur 06A.
- **Keine Regression:** Auf den 15 realen Vergleichspaaren geht kein exaktes Kennfeld verloren; Datentypen, Achsen und
  Achsadressen bleiben gleich oder werden besser (nur MSD80). Synthetische Fälle: ein exakter Fund mehr,
  Negativkontrollen unverändert.

**Stabilität und Speicher**

- **Keine globalen Zwischenspeicher mit ganzen Firmwaredateien:** C16x-Ladeadresse und A2L-Referenz hielten in
  1.19.0 bis zu 8 + 4 vollständige Images über das Schließen eines Projekts hinaus. Speicher nach 15 Scans
  verschiedener Dateien jetzt konstant (+0,03 MB statt wachsend).
- **A2L-Zwischenspeicher gegen veraltete Definitionen:** Eine unter demselben Pfad geänderte A2L (auch bei gleicher
  Größe) lieferte in Namensübertragung und Versionsvergleich die Kennfelder der alten Fassung. Schlüssel ist jetzt der
  Inhalt (SHA-256) von A2L und Firmware; jeder Aufrufer erhält eine eigene Kopie.
- **Parallele Zugriffe:** Der A2L-Zwischenspeicher ist gesperrt und liefert jedem Thread die richtige Definition
  (Test mit 8 Threads).

**Windows**

- **Dateiversion:** `ECU-Studio-AI.exe` und der Installer zeigen in den Dateieigenschaften die Programmversion
  (bisher 0.0.0.0). Das ist keine digitale Signatur; die EXE bleibt ohne Authenticode-Signatur.
- **Build-Prozess:** Der Compiler-Aufruf des Startprogramms ist eine eigene, getestete Funktion; ein Test prüft die
  Build-Funktionen auf undefinierte Namen.
- **CodeQL:** `tests/test_a2l_records.py` wurde vom Code-Scanning übersprungen, weil eine Docstring-Zeile als
  Kodierungsangabe gelesen wurde. Behoben, mit Test für alle Python-Dateien.
- **Neues Werkzeug** `tools/negative_benchmark.py` für reproduzierbare Fehlfund-Messungen.

**Bekannte Einschränkungen**

- Die TriCore-Codeerkennung bleibt **experimentell**; es gibt keinen unabhängigen, vollständigen TriCore-Blindtest.
- Die 875 verbleibenden Funde auf den offenen Firmwareständen sind **nicht** als echte Kennfelder bestätigt; ohne
  Symbole (ELF/Map) ist ihre Richtigkeit unbekannt. Keine allgemeingültige Präzisionsangabe.
- Für HC11-/8051-Images über 64 KiB (Speicherbänke) gibt es keine validierten Code-Belege; sie erhalten keine mehr.
- Die Ursache des einmaligen GUI-Absturzes vom 01.11.2026 ist weiter unbekannt (seither nicht reproduziert).
- Als „nicht validiert“ geführte Steuergerätefamilien bleiben es ([ECU-Unterstützung](docs/ECU_SUPPORT.md)).

## 1.19.0 (04.11.2026)

Kennfelderkennung ohne Definition, abgesichert durch eine abschließende Prüfung; Lerndaten ohne nachweisbare Freigabe
sind entfernt, die App zeigt die Art des Belegs statt Prozentwerten. Messungen, Daten und Grenzen:
[Entwicklungsbericht](docs/ANALYSE_2026-11-01.md) und [Validierungsbericht](docs/VALIDIERUNG_1.19.0.md). Status je Funktion: *validiert* = an unabhängigen Referenzen
nachgewiesen, *experimentell* = vorhanden, aber nicht unabhängig geprüft.

- **TriCore-Programmcode (experimentell):** Interpolationsaufrufe, die einen Datensatzkopf übergeben (Anzahl und
  Stützstellen beider Achsen vor den Daten, auch gemischt 8/16 Bit), werden erkannt. Die Zellbreite kommt aus den
  Ladebefehlen der Routine ohne die Zählerzugriffe. Bedingte Sprünge werden verfolgt. Erwartet eine Routine ihre
  Argumente in anderen Registern als `a4`/`a5`/`a6`, wird die Belegung aus ihrem Aufrufverhalten abgeleitet.
  Gemessen nur am MSD80-Vollflash I8A0S, an dem auch entwickelt wurde (Teil-XDF): 73 → 84 von 99 Kennfeldern exakt,
  Kennlinien 164 → 173. Netto 11 mehr: 13 Kennfelder sind neu exakt, **2 in 1.18.2 exakte Kennfelder sind es nicht
  mehr** (0x4FB18 6 × 7 u16, 0x5604C 6 × 8 u16; bekannte Regression, Aufgabe für 1.19.1). Für andere TriCore-Stände
  gibt es keine unabhängige Referenz. Auf allen anderen Vergleichspaaren sind exakte Kennfelder, Datentypen, Achsen
  und Achsadressen gleich wie in 1.18.2.
- **Drei Erkennungsebenen:** Definitionen bleiben unverändert. Funde aus Code und Struktur füllen Lücken, bevor
  Datenmuster und KI zum Zug kommen. Findet die Erkennung über Programmcode oder Struktur dieselbe Tabelle wie eine
  Definition, gilt die Definition als „unabhängig bestätigt“ (nicht als geprüft). Ein Fund allein über Datenmuster
  stützt nur die Lage und wird getrennt gezählt. Widersprüche (Start, Größe, Zellbreite, Byte-Reihenfolge, belegtes
  Vorzeichen) stehen im Scanbericht. Ein Fund, der eine Definition teilweise überlappt, wird nicht mehr zusätzlich in
  die Liste übernommen.
- **Falsche Definition erkannt:** Kehren sich bei mehr als 10 % der prüfbaren Kennfelder die Achswerte um, warnen
  XDF-Import und Scan, dass die Definition vermutlich zu einem anderen Softwarestand oder einer anderen Familie
  gehört. Gemessen an lokalen Paaren: passende Definitionen 0,1–0,8 %, falsche 87–97 %. Leere oder gelöschte
  Tabellenbereiche sind nur noch ein Hinweis, keine Warnung (sie sind bei unbenutzten Funktionen üblich).
- **Datentyp nicht erfunden:** Ist das Vorzeichen nicht durch Programmcode belegt und entscheiden die Bytes es, zeigt
  der Inspektor die andere mögliche Lesart.
- **Identifikation mit Stufe:** eindeutig, wahrscheinlich, mehrdeutig oder unbekannt, jeweils mit Grund.
- **Prüfliste** (Werkzeuge): erkannte Kennfelder nach Prüfbedarf, mit Gründen und gemeinsamen Achsen. Bestätigen und
  Ablehnen werden im Projekt gespeichert und gelten nur für die Originaldatei, auf der sie getroffen wurden. Unter
  „Entscheidungen …“ lässt sich jede Entscheidung zurücknehmen. Eine abgelehnte Tabelle bietet ein neuer Scan nicht
  wieder an, außer sie wird jetzt mit stärkerem Beleg gefunden; dann erscheint sie mit Hinweis.
- **Namensübertragung zwischen Softwareständen:** Vorschläge, die die Erkennung im Zielstand an derselben Stelle mit
  gleicher Größe, Zellbreite und Byte-Reihenfolge findet, sind gekennzeichnet. Gemessen an MED17 (Entwicklungsdaten):
  „ähnliche Werte“ 92 → 99 % richtig (nicht unabhängig validiert; die App zeigt diese Quoten nicht an). Findet die Erkennung dort andere Achsen, gilt das nicht als Bestätigung. Ist
  eine Achse am Zielort nicht bestätigt, werden ihre Werte nicht mehr mitübertragen; vorher waren bei 296 von 941
  solcher Achsen die Werte falsch. Vorschläge ersetzen beim Übernehmen eine ungeprüfte, unbenannte Erkennung an
  derselben Stelle. Bisher wurden gerade die bestätigten Vorschläge übersprungen.
- **Lernmodelle ohne nachweisbare Freigabe entfernt:** Das seit 1.15.0 mitgelieferte Lernmodell für Datenmuster-Funde
  wurde unter anderem mit einer Datei trainiert, deren Herkunftsvermerk Training ausschließt, und mit Daten ohne
  dokumentierte Freigabe. Es ist aus Programm, ZIP, Installer und Quellcode entfernt, ebenso das
  MS43-Strukturmodell (keine Trainingsfreigabe) und die Tabelle der gemessenen Trefferquoten (gemessen an Dateien
  ohne geklärte Herkunft). Die Git-Historie bleibt unverändert, Prüfsummen und Herkunft stehen in der
  [Modellkarte § 2e](docs/MODELLKARTE.md). Der Build bricht ab, wenn eine dieser Dateien (auch umbenannt) wieder in
  ein Paket gerät. Ein neues Modell wird nur mit dokumentierter Freigabe seiner Trainingsdaten angewendet.
- **Folgen für die Erkennung:** Exakte Kennfelder, Datentypen, Achsen und Achsadressen bleiben auf allen 15
  Vergleichspaaren gleich. Ohne Modell erscheinen aber mehr ungeprüfte Datenmuster-Funde (z. B. ME9: Präzision
  62 → 42 %, MS45: 66 → 38 %). Formhinweise des MS43-Modells gibt es nicht mehr; sie betrafen nur Kennfelder, die die
  mitgelieferte MS43-Definition ohnehin enthält.
- **Art des Belegs statt Prozentzahl:** Jeder automatische Fund zeigt *Code-Beleg*, *Strukturbeleg* oder
  *Datenmuster-Vermutung*. Das ist keine Wahrscheinlichkeit und nicht unabhängig validiert; der Tooltip sagt das.
  TriCore-Codebelege sind als experimentell markiert. Der Katalogfilter nutzt dieselben Stufen. Quoten, die
  1.15.0–1.18.2 in Projekten gespeichert haben, werden beim Laden entfernt; eigene Notizen bleiben. Die historischen
  Werte mit ihrer Herkunft stehen in der Modellkarte.
- **Prüfliste:** Reine Datenmuster-Vermutungen ohne Widerspruch stehen als eigene Gruppe nach den Funden mit Code-
  oder Strukturbeleg, jede Zeile als „Vermutung“ gekennzeichnet. Die Gruppe ist beim Öffnen aufgeklappt, weil sie
  auch echte Kennfelder enthält (MS42: alle 22 exakten Funde, MS45: 21 von 30), und lässt sich einklappen
  („Datenmuster-Vermutungen anzeigen“). Alle Funde bleiben im Projekt, im Katalog und im Filter.
- **Training reproduzierbar:** Datensatz mit Herkunft, Familien-Auslassung, Seed, Protokoll und Ersetzungsregel.
  Trainiert wird nur mit Daten, deren Freigabe festgehalten ist (`training_allowed`), und nur ein so trainiertes
  Modell wird im Scan angewendet. Ein freigegebener Datensatz mit vollständiger Referenz liegt derzeit nicht vor.
- **Scan:** benannte Stufen in der Statusleiste, durchgehend steigender Fortschritt, schnellere Achsensuche bei
  identischen Ergebnissen. Mit einer großen geladenen XDF fror das Fenster nach dem Scan bisher 35–43 s ein
  (MED17 mit 3446 Definitionen); die Übernahme der Funde dauert jetzt unter 0,3 s bei gleichem Ergebnis.
  Musste das Fenster während eines Scans neu zeichnen (erste Anzeige einer Datei, Schließen der Prüfliste), stand es
  bis zum Scan-Ende still (MS43: 4,7–5,1 s, auch in 1.18.2); jetzt längste Pause 0,11 s bei gleicher Scandauer.
  Beendete Hintergrundaufgaben werden vor dem Freigeben und beim Schließen abgewartet.
- **Bekannte Grenzen:**
  - Die Präzision der Funde aus Programmcode ist nicht gemessen. Die TriCore-Codeerkennung bleibt experimentell.
  - Bosch EDC17 setzt Tabellenzeiger zur Laufzeit über `a9`, das ist statisch nicht auflösbar.
  - EDC17, MG1, MD1, Simos und SID bleiben nicht validiert. Die früheren Hersteller-A2L-Messungen (MSD80, MSD85,
    EDC16, EDC17CP09) lassen sich lokal nicht wiederholen und gelten als historisch.
  - Ein einmaliger Absturz (Zugriffsverletzung) vom 01.11.2026 trat in den späteren Belastungsläufen nicht wieder
    auf. Seine Ursache ist unbekannt.
  - Liegt der Programmordner tiefer als rund 200 Zeichen, startet das Programm nicht (Windows-Pfadlänge).
  - Ein Abbruch wirkt bei MS43 erst nach 3–5 s, weil das Einlesen der mitgelieferten Definition nicht unterbrechbar
    ist. Funde eines abgebrochenen Scans werden nicht übernommen.
  - Geplante Arbeiten für 1.19.1: [Aufgaben](docs/AUFGABEN_1.19.1.md).

## 1.18.2 (01.11.2026)

Sicherheitskorrektur des Firmware-Schutzes und Nacharbeit am Programm-Symbol. Kennfelderkennung, Import,
Bearbeitung, Prüfsummen, Vergleich, Projekte und Update-System sind unverändert.

- **Firmware-Schutz: Bildprüfung geschlossen (Sicherheitskorrektur).** In 1.18.1 ignorierte die PNG-Prüfung Bytes
  hinter dem Ende des komprimierten Bilddatenstroms. Eine PNG mit 5 000 angehängten Bytes in einem IDAT-Chunk
  mit korrekter Prüfsumme wurde angenommen und normal angezeigt. Jetzt wird schrittweise und speicherbegrenzt
  entpackt; jedes Byte muss zum Strom gehören, die Pixelmenge muss genau stimmen, die Zeilenfilter müssen gültig
  sein. Dazu kommen Chunk-Reihenfolge, Farbtiefen und eine Grenze von 64 MiB gegen Dekompressionsbomben. GIF-Bilder
  werden jetzt LZW-dekodiert (keine Daten mehr hinter dem Endecode), Text-Metadaten in PNG, GIF und JPEG werden auf
  eingebettete Hex-/Base64-Daten geprüft, binäre Metadaten sind auf 16 KiB begrenzt, ICO-Einträge müssen zum
  Verzeichnis passen. JPEG und WEBP brauchen eine Freigabe nach Sichtprüfung, weil ihre Bilddaten nicht dekodiert
  werden. Eine Datei mit Bild-Endung, die gar kein Bild ist, wird abgewiesen. Alle Bilder im Repository bestehen
  die neue Prüfung.
- **Programm-Symbol in kleinen Größen und in der Taskleiste:** Bei 16, 20 und 24 Pixeln war das Symbol nur ein
  blauer Fleck; dort gibt es jetzt eine vereinfachte, pixelgenau gezeichnete Variante (Chip, Anzeige, Kennlinie,
  ohne Ring). Ab 32 Pixeln bleibt das bisherige Bild unverändert. Startmenü- und Desktop-Verknüpfung tragen jetzt
  dieselbe Windows-App-ID wie das Programmfenster, und das Fenster nennt `ECU-Studio-AI.exe` als Startbefehl. Das
  Anheften an die Taskleiste startet also das Programm, nicht `pythonw.exe` mit Python-Symbol. Die Verknüpfungen
  bekommen die App-ID bei der Installation mit dem Installer von 1.18.2; eine schon angeheftete Schaltfläche
  einmal lösen und neu anheften.
- **Bekannte Grenzen:** Daten in den Bildpixeln selbst erkennt keine Strukturprüfung (neue Bilder vor dem Push
  ansehen); JPEG und WEBP brauchen eine Freigabe. Startmenü, Desktop-Verknüpfung und Anheften nach echter
  Installation wurden nicht in einer isolierten Umgebung getestet.

## 1.18.1 (31.10.2026)

- **Programm-Symbol:** ECU Studio AI hat ein eigenes Symbol (Chip mit Kennfeld) für die .exe, Explorer,
  Startmenü, Desktop-Verknüpfung, Installer, Deinstallationseintrag, alle Fenster und die Taskleiste (eigene
  Windows-App-ID, damit dort nicht das Python-Symbol erscheint). Die ICO enthält 16 bis 256 Pixel und wird mit
  `python -m ecu_studio.tools.make_app_icon BILD.png` aus einer Vorlage erzeugt.
- **Firmware-Schutz prüft Bilder jetzt strukturell:** Bisher genügte bei ICO der Dateikopf, und eine PNG mit
  beliebigen Daten vor `IEND` wäre durchgegangen. Jetzt werden PNG-Chunks samt Prüfsumme und Pixelmenge, GIF- und
  JPEG-Blöcke, ICO-Einzelbilder und WEBP-Länge geprüft; Metadaten sind auf 64 KiB begrenzt.

## 1.18.0 (31.10.2026)

- **Offline zuerst: automatische Update-Prüfung ab Werk aus.** Ohne eigene Einstellung baut ECU Studio AI keine
  Netzwerkverbindung mehr von selbst auf. „Einstellungen → Automatisch nach Updates suchen“ schaltet sie ein; eine
  bereits gespeicherte Wahl (ein oder aus) bleibt erhalten. „Jetzt nach Updates suchen“ funktioniert unverändert.
  Die Prüfung fragt nur die GitHub-Releases-API ab und sendet keine Dateien.

- **Lokale Referenzsuche beim Öffnen einer BIN:** Projekte und Kennfeldpakete werden jetzt auch über gleiche
  Hardware- und Softwarenummern gefunden (eigene indizierte Tabelle; ältere Einträge werden beim Öffnen aus den
  gespeicherten Metadaten ergänzt, ohne eine BIN zu lesen). Jeder Vorschlag zeigt Stufe und Grund: „nachgewiesen“
  nur bei identischer Datei (SHA-256), „wahrscheinlich“ bei gleicher Softwarenummer (mit oder ohne Hardware),
  „mehrdeutig“ bei nur gleicher Hardwarenummer oder Familie. Bisher zählten nur gleicher Hash und gleiche Familie,
  auf 50 Einträge begrenzt, sodass ein Projekt mit gleicher Softwarenummer fehlen konnte. „Bestehende Projekte
  indexieren …“ schreibt in wenigen Transaktionen statt einer je Projekt, zeigt Fortschritt, lässt sich abbrechen
  und meldet Fehler gesammelt. Synthetischer Benchmark mit 20 000 Projekten und 2 000 Paketen
  (`python -m ecu_studio.tools.library_benchmark`): Datenbankanteil je indiziertem Projekt 17,4 → 0,27 ms,
  Vorschläge beim Öffnen 25,5 → 28,2 ms, einmalige Ergänzung beim ersten Öffnen 0,3 s.

- **Definition bearbeiten und XDF-Export, Fehlerbehebungen:** Eine strukturelle Änderung (Adresse, Größe,
  Datentyp, Byte-Reihenfolge, Faktor/Offset, Achsenadresse oder -werte) setzt den Prüfstatus einer geprüften
  Definition jetzt zurück; nur ein ausdrücklicher Klick auf „Fachlich geprüft“ bestätigt ihn erneut. Vorher blieb
  er mit einer Warnung bestehen. Eine gespeicherte Achsenadresse lässt sich im Dialog durch Leeren des Feldes
  entfernen (vorher blieb sie erhalten). Der XDF-Export schreibt in eine temporäre Datei, prüft sie per Rückimport
  und ersetzt das Ziel erst danach in einem Schritt; bei Abweichung oder Schreibfehler bleibt eine vorhandene Datei
  unverändert. Die Rückimport-Prüfung verglich bisher falsche Paare, sobald eine ungültige Definition im Katalog
  stand, und meldete dann fälschlich „Datei nicht verwenden“. Der Bericht sagt jetzt ausdrücklich, dass der
  Rückimport mit dem eigenen Import erfolgt und kein Test in TunerPro ist.

- **Firmware-Schutz für das Repository:** Pre-Commit- und Pre-Push-Hooks (`.githooks/`, aktivieren mit
  `python src\ecu_studio\tools\firmware_guard.py install`) blockieren Firmware-, Dump-, Definitions-, Archiv- und
  Datenbankdateien, umbenannte Binärdateien, eingebettete Hex-/Base64-/Intel-HEX-Daten, Dateien über 1 MiB, private
  Datenordner und den konfigurierten lokalen Datenordner. Geprüft wird der Index (auch bei selektivem Staging) bzw.
  jeder ausgehende Commit samt Commit-Nachricht und dem ganzen gepushten Baum. Öffentliche Ausnahmen (synthetische
  Beispiele, mitgelieferte GPL-XDFs) gelten nur für Pfad + SHA-256. CI prüft den Baum erneut. Die bisherige Historie
  wurde vollständig geprüft: keine Firmware ([Beschreibung und Restrisiken](docs/FIRMWARE_PROTECTION.md)).

- **Dokumentation und App-Daten aktualisiert:** „Hilfe → Unterstützte Steuergeräte“ führt MSD80 jetzt als TriCore
  (vorher PowerPC), MSD85 als ungeprüft und Delco Multec S als nicht validiert; Messwerte unverändert. PROGRESS.md mit
  den TriCore-Stufen, Roadmap-Grafik auf 1.17.0, Modellkarte mit den heutigen Trefferquoten je Beweisart und dem
  Lernmodell, Beweisart-Tabelle der README an die Kalibrierdaten angeglichen. Herkunftsangaben zu nicht
  mitgelieferten Referenz- und Trainingsdateien entfernt, ebenso `firmware_holdout sources` samt Quellenliste.

- **TriCore-Zelltyp aus dem Programmcode (MSD80):** Breite und Vorzeichen einer Tabelle folgen aus den
  Ladebefehlen ihrer Interpolationsroutine, deren Basis vom Tabellenzeiger `a4` abgeleitet ist; nur bei
  übereinstimmenden Zugriffen, sonst bleibt der Typ als ungeprüft markiert. Diese Breite hat Vorrang vor einer
  zufällig exakt gefüllten Lücke (22 von 832 Fällen: zwei gleich große Bytetabellen hintereinander). Alle per
  `a4` an bekannte Kennfeldroutinen übergebenen Adressen begrenzen jetzt die Lücke. Eine Kennfeldroutine nach
  Achsensuche muss Tabellenzellen lesen. MSD80 I8A0S (Entwicklungsdaten): exakt 71 → 73 von 99, Typ richtig
  53 → 62, Konflikte unverändert; MS42/MS43, Negativkontrollen und EDC17C69 unverändert
  ([Bericht, Abschnitt 11](docs/ANALYSE_2026-10-30.md)).
- **Delco D98 / Multec S:** Recherche dokumentiert; kein rechtmäßig nutzbares Abbild gefunden, daher keine
  Erkennungsmetrik ([Recherche](docs/DELCO_D98_RESEARCH.md), [Benchmark](docs/DELCO_D98_BENCHMARK.md)).

- **TriCore-Aufrufe, zweite Stufe (MSD80):** Achszeiger, die eine Funktion früh auf dem Stack ablegt und erst
  vor dem Aufruf wieder lädt, werden über die nächste vorangehende Belegung des Slots aufgelöst (nur bei
  einmaliger sp-Änderung und ohne herausgegebene Slotadressen). Getrennte Interpolation (Achsensuche je Achse,
  danach Kennfeldaufruf nur mit Daten) wird pfadgebunden erkannt; Routinenrollen folgen aus dem Aufrufverhalten,
  die Zellbreite nur aus exakter Lückenfüllung. Eigene, nicht kalibrierte Evidenzklasse `code:call-pre`.
  MSD80 I8A0S (Entwicklungsdaten): exakte 2D-Kennfelder 61 → 71 von 99, Konflikte mit der XDF 13 → 11,
  Gruppenpaare 17 → 33. MS42/MS43, alle Negativkontrollen und EDC17C69 unverändert. Behoben: 16-Bit-`ld.a a15,[sp]`
  verwarf den alten a15-Wert nicht ([Bericht, Abschnitt 10](docs/ANALYSE_2026-10-30.md)).

- **Kennfelder aus TriCore-Interpolationsaufrufen** (Siemens MSD80 und andere Vollflash-Images mit derselben
  Aufrufkonvention): Der Code übergibt Tabellendaten in `a4` und die Köpfe von X-/Y-Achse in `a5`/`a6`. Der neue
  Decoder `core/tricore_refs.py` liest daraus Start, Größe und Achsen; die Zellbreite folgt ohne Referenz aus dem
  nächsten benannten Objekt. Gemessen an einem MSD80-Vollflash (I8A0S, Community-XDF, Entwicklungsdaten): exakte
  2D-Kennfelder 39 → 61 von 99, Kennlinien 115 → 160 von 262, gemeinsame Achsen 17/17. Keine neue Kollision mit
  der Referenz; MS42/MS43 und alle Negativkontrollen unverändert; EDC17C69 bleibt ohne Treffer. Eigene,
  nicht kalibrierte Evidenzklasse `code:call`. Reine Kalibrierbereiche (S19) enthalten keinen Code und bleiben
  unverändert. MSD80 ist nachweislich TriCore, nicht PowerPC
  ([Bericht](docs/ANALYSE_2026-10-30.md)).

- **Kennfelddefinition bearbeiten / prüfen …** (Strg+E, Werkzeuge und Kontextmenü der Kennfeldliste): Name,
  Beschreibung, Adresse, Größe, Datentyp, Byte-Reihenfolge, Faktor/Offset, Einheiten, X-/Y-Achsenadresse mit eigenem
  Datentyp und Faktor, Prüfstatus. „Prüfen“ zeigt Änderungen, Warnungen und eine Vorschau der Werte aus den
  aktuellen Dateibytes; „Übernehmen“ erst danach und nur nach Bestätigung, als rückgängig machbare
  Definitionsänderung. Die BIN wird nie verändert; „geprüft“ setzt nur der Nutzer. Achsen werden nur neu gelesen,
  wenn der Nutzer ihre Leseart ändert (sonst blieben importierte Achsen mit unbekannter Skalierung nicht erhalten).
- **Kennfelder als TunerPro-XDF exportieren …** (Datei-Menü): XML-XDF 1.70 für Tabellen, Kennlinien und Konstanten
  mit 8/16/32 Bit, Vorzeichen, Byte-Reihenfolge, Speicherordnung, Strides, Formel, Einheiten und Ordner. Achsen als
  feste Stützstellen (folgen keiner späteren Achsenänderung). 32-Bit-Gleitkomma und ungültige Definitionen werden
  mit Grund ausgelassen. Jeder Export wird sofort mit dem eigenen XDF-Importer zurückgelesen und Feld für Feld
  verglichen; nur dann meldet die App „Rückimport geprüft“. In TunerPro selbst ist der Export nicht getestet.
- Konfidenzfilter „Noch nicht manuell geprüft“: alle Kennfelder, die der Nutzer noch nicht bestätigt hat.

- Open-Source-Detektoren am fixierten Quellstand verglichen; zwei eigenständig implementierte Strukturversuche
  bleiben außerhalb des produktiven Scanners. Neuer `tools.detector_benchmark` nutzt die bestehenden
  hashgebundenen Messungen für Baseline, Einzelversuch und konservative Kombination.
- Negative Achszeiger werden vor dem Bytezugriff abgewiesen; keine Dateiumwicklung durch Python-Indizierung.
- Wiederholte Record-Oberflächenprüfungen werden pro Scan begrenzt wiederverwendet. Auf der synthetischen
  64-KiB-Rampenkontrolle sinkt der Median von 35,965 auf 8,750 s bei identischen Resultaten; kein allgemeiner
  ECU-Geschwindigkeitsfaktor. Neue reale Kennfeldtreffer sind nicht nachgewiesen.
- [Quellcodevergleich, Herkunft, Messungen und Grenzen](docs/OPEN_SOURCE_DETECTION_BENCHMARK.md).

## 1.17.0 (24.10.2026)

**Offenes Kennfeldpaket und integrierter Projektworkflow**
- Bestehendes JSON-Map-Pack auf Version 2 erweitert: Original-Hash/-Größe, erkannte ECU-/HW-/SW-Kennungen,
  Definitionen inklusive Strides, Achsadressen und Gruppen, optionale Beschreibungen/Belege und Integritäts-Hash.
  Keine Firmware oder Patches. Format 1 bleibt lesbar; unbekannte Felder werden angezeigt und blockieren die Übernahme.
- Importvorschau mit Konflikten; keine Überschreibung vorhandener Definitionen und keine automatische Verifikation.
  Abweichende Hashes laufen mit lokaler Quell-BIN durch den bestehenden Softwarestand-Vergleich statt an gleiche Offsets.
- Paketübernahme plus Projektversionsstand sind als gemeinsame Katalogtransaktion mit Strg+Z/Strg+Y rückgängig machbar,
  in zeitlicher Reihenfolge mit Byte-Bearbeitungen. Lokaler Projektindex merkt Pakete und bietet beim Öffnen Vorschläge an.
- Export: alle, bestätigte oder ausgewählte Definitionen; Achsadressen/Gruppen optional; private Freitexte standardmäßig aus.
- `tools.validation_report` verbindet die bestehenden Benchmarks und Fehlfundanalysen mit lokalem SHA-256-Manifest,
  getrennten Datenrollen und JSON-/Markdown-Ausgabe. Geänderte Referenz, Rolle oder Software ist nicht vergleichbar.
- Keine Änderung am Scanner oder an OEM-Korrektursperren. Prioritätsfamilien ohne Referenzen bleiben **nicht neu gemessen**.
  [Format](https://github.com/PCTestAdmin/ECU-Studio-AI/blob/v1.17.0/docs/MAP_PACK.md),
  [Messworkflow](https://github.com/PCTestAdmin/ECU-Studio-AI/blob/v1.17.0/docs/REFERENCE_VALIDATION.md),
  [technischer Prüfbericht](https://github.com/PCTestAdmin/ECU-Studio-AI/blob/v1.17.0/docs/ANALYSE_2026-10-24.md).
- Geprüft: 591 Tests bestanden, 7 optionale Referenztests übersprungen; synthetischer GUI-Ablauf und Windows-Paketbau.
  Die MS42-Kontrolle bleibt bei 22/213 exakten 2D-Layouts. Kein neuer unabhängiger OEM- oder Transfernachweis.

## 1.16.4 (23.10.2026)

Bericht mit allen Messungen: [docs/ANALYSE_2026-10-23.md](docs/ANALYSE_2026-10-23.md).

**Projektkompatibilität und Werteübernahme**
- Kennfeldfelder aus einer neueren Projektversion werden beim toleranten Öffnen weiterhin nicht angezeigt,
  aber jetzt verlustfrei am Kennfeld mitgeführt und beim Speichern unverändert zurückgeschrieben.
- Unabhängige synthetische Transfer-Matrixtests decken mehrere Softwarestand-Layouts, Datentypen, Byte-Reihenfolgen,
  Skalierungen, Überlauf-/Review-Sperren und den gemeinsamen Undo-Schritt ab. Das ist kein OEM-Nachweis.

**Gemeinsame Achsen (Gruppenkennfelder)**
- Kennfelder kennen die Dateiadresse ihrer X-/Y-Stützstellen (A2L `STD_AXIS`/`COM_AXIS` mit Achsobjekt-Namen,
  XDF eingebettete und verlinkte Achsen, Kopf-/Kennlinien-Datensätze und Code-Verweise der Erkennung). Gespeichert
  im Projekt; alte Projekte laden unverändert.
- Neues Modul `core/axis_groups.py`: Gruppen **nur über dieselbe Achsadresse**, mit Evidenz *aus Definition* oder
  *strukturell, ungeprüft* und Markierung *unsicher* bei Widersprüchen. Gleiche Achswerte an anderer Adresse sind nur
  eine Hypothese. Katalog („Achse geteilt“), Detailbereich, Funktionsgruppen (inkl. CSV) und Funktionsgraph zeigen
  die Gruppen; der Funktionsgraph gruppierte vorher nach gleichen Achswerten.
- Gemessen an MS43 430069 (Rolle *training*): 491 von 491 erkannten Gruppenpaaren richtig, 86 % der Referenzpaare
  unter den exakt gefundenen Kennfeldern.

**Softwarestände vergleichen und Definitionen übernehmen** (*Werkzeuge*, neu)
- Zuordnung über eindeutige Anker in Klassen exakt / strukturell / wahrscheinlich / mehrdeutig / nicht zuordenbar;
  gleiche Adresse allein ist kein Beleg. Differenzen je Kennfeld, zwei synchronisierte Wertetabellen, Filter,
  Liste „nur in Stand B“.
- Übernahme nur von Definitionen (BIN unverändert), alles oder nichts, „wahrscheinlich“ nur mit Bestätigung,
  mehrdeutig nie; Protokoll im Projekt-Journal und Versionsstand mit den übernommenen Definitionen.
- MS43 E46 → E39 (1454 Definitionen, 0,31 s): alle 1140 zugeordneten am richtigen Ort. Zugeordnet wird über die
  Originale beider Stände, Bearbeitungen in Stand A ändern die Zuordnung nicht.
- **Werteänderungen von Stand A übertragen …**: markierte, eindeutige Zuordnungen gehen an den geprüften
  Delta-Transfer (bestätigte Identität und Definitionen, gleiche Achsen und Einheiten, Vorschau, ein Undo-Schritt).
  Nicht bestätigte Achsen in Stand B werden bei der Definitionsübernahme nicht aus Stand A übernommen.

**Projektbibliothek und Versionen**
- Projektliste mit Familie, HW/SW-Kennung, Definitionsquellen, App-Version, geprüften/ungeprüften/geänderten
  Kennfeldern und Versionen; eigene Tags und Kommentare; Filter nach Familie und Tag. Die Angaben stehen in
  zusätzlichen Tabellen: Ältere Versionen öffnen und beschreiben dieselbe Projektdatenbank weiterhin.
- Tests laufen mit temporären Benutzerordnern und berühren die echte Projektdatenbank nicht mehr.
- **Projekte aus neueren Versionen** öffnen jetzt mit einer Warnung, die die unbekannten Kennfeldangaben nennt
  (sie bleiben beim Speichern unverändert erhalten), statt mit einem Fehler abzubrechen. Hinweis: Projekte dieses Stands lassen
  sich in 1.16 und älter **nicht** öffnen – dort fehlt diese Toleranz noch.
- Versions-Explorer: zwei beliebige Stände vergleichen (Bytes, Kennfelder, Definitionen).

**Messwerkzeuge**
- `tools/miss_analysis`: Ursachen verfehlter Referenzkennfelder je Paar.
- `benchmark_suite`: Version, Commit, Referenzquelle/-lizenz, Achsadress- und Gruppenkennzahlen, `--baseline` für
  einen Vorher/Nachher-Bericht (mehr Kandidaten allein gilt nie als Verbesserung).

**Nicht erreicht:** Keine Änderung an der Kennfeldsuche. Die Referenzpaare der Prioritätsfamilien (EDC17CP09, EDC16,
MSD80/85) waren nicht verfügbar; zwei an MS42/MS43 geprüfte Ansätze für Gruppenkennfelder wurden wegen zu geringer
Präzision verworfen (Bericht, Abschnitt 3).

## 1.16.3 (22.10.2026)

- **Updater repariert:** Der PowerShell-Updater läuft jetzt mit einem Arbeitsordner außerhalb der Installation,
  damit Windows den Installationsordner beim Austausch nicht selbst als „in Benutzung“ sperrt.
- Der Austausch wartet bei kurzfristigen Windows-Dateisperren bis zu 30 Sekunden und bricht danach unverändert ab.
- Nutzer von 1.16.2 müssen 1.16.3 einmal manuell über ZIP oder Installer installieren: Der bereits installierte
  1.16.2-Updater kennt den externen Arbeitsordner noch nicht. Danach funktionieren automatische Updates wieder.

## 1.16.2 (22.10.2026)

**Prüfsummen: Bosch MED17/EDC17-Blockverfahren** (neu: *Werkzeuge → EDC17/MED17-Prüfsummenblöcke prüfen / korrigieren …*)
- Neues Modul `core/edc17_checksum.py` liest die selbstbeschreibenden Bosch-Prüfsummenblöcke (Signatur
  FADECAFE/CAFEAFFE), rechnet TriCore-Flash-Adressen (0x8/0xA-Alias) auf Dateioffsets um und rechnet die drei
  dokumentierten Verfahren nach: CRC32 (reflektiert, Startwert 0xFADECAFE, gespeichert als Komplement),
  ADD32 (Dword-Summe) und ADD16 (16-Bit-Wortsumme mit dokumentiertem Schlusswort). Ein Block gilt nur als
  **nachgewiesen**, wenn er den gespeicherten Wert aus dem **unveränderten Original** exakt reproduziert; aus dem
  Familiennamen wird nichts geschlossen.
- Korrektur nur für additive Blöcke (ADD32/ADD16) über ihr Kompensationswort, mit Byte-Vorschau, Endprüfung und
  Rücknahme. CRC32-Blöcke werden nur geprüft (könnten Signaturen/Sicherheitsfelder abdecken – bewusst nicht
  angefasst). Keine Signatur-Umgehung, keine Flashfreigabe.
- Der Prüf-/Exportbericht (`audit_export`) warnt jetzt auch bei falschen EDC17/MED17-Blockprüfsummen.
- Korrektur schreibt alle Kompensationswörter in **einem** Undo-Schritt: ein einziges Strg+Z nimmt die gesamte
  Korrektur zurück (vorher nur das zuletzt geschriebene Feld).
- Eindeutiger Prüfstatus **vollständig / teilweise / nicht prüfbar**: `check_current`/`verify` und die Oberfläche
  weisen nicht am Original nachgewiesene Strukturen jetzt klar als ungeprüft aus, statt für einige Strukturen einen
  positiven Status zu zeigen.
- Strengere Grenzprüfung: Jede Prüfsummenstruktur muss vollständig innerhalb ihres Blocks liegen; Strukturen
  beschädigter/ungewöhnlicher Dateien, deren Bereich aus dem Block fällt, gelten als „nicht prüfbar“ und erzeugen
  keinen irreführenden Treffer und kein Schreibziel.
- `tools/validate_pair` misst zusätzlich die EDC17/MED17-Prüfsummenabdeckung (nicht nur die Kennfelderkennung).
- Herkunft des Blockformats: öffentlich dokumentiertes Bosch-Layout, gegengeprüft am MIT-lizenzierten
  medc17-checksum-tool (Connor Howell). Die Mechanik ist synthetisch im Bosch-Format end-to-end getestet
  (`tests/test_edc17_checksum.py`, u. a. unabhängige CRC-Gegenrechnung). **Ein OEM-Nachweis an echter EDC17CP09-
  Firmware steht aus – es liegt keine echte Firmware im Repository** (siehe `docs/ECU_SUPPORT.md`). EDC17/MED17-
  Korrekturen sind ohne einen SHA-256-gebundenen OEM-Nachweis gesperrt; Teilstrukturen werden nie korrigiert.
- EDC16U1/U31/U34: selbstbeschreibende FADECAFE/CAFEAFFE-Bereiche mit BE-DWORD-Summe `0xD01FE500` werden
  geprüft und nur nach vollständigem Originalnachweis sowie OEM-Freigabe korrigiert. Ohne OEM-Eintrag bleibt die
  Funktion bewusst im Prüfmodus.
- OEM-Freigaben akzeptieren nicht mehr nur Metadaten: `checksum_validation.py` verlangt mindestens zwei
  verschiedene vertrauenswürdige Ed25519-Signaturen über eine kanonische, SHA-256-gebundene Bescheinigung und
  einen Hash der Evidenz. Die menschliche Unabhängigkeit bleibt ein Review-Prozess und wird nicht behauptet.

- Hinweisbalken nach dem Öffnen: Siemens-Dateien ohne Bosch-EPK (MS41/MS42/MS43, GS20) galten als „nicht
  bestimmbar“, obwohl die App sie an ihren Softwaremarkern erkennt (Titelzeile). Die Erkennung nutzt diese Marker
  jetzt auch für Hinweisbalken, Kennungsanzeige und Unterstützungsstatus.

## 1.16.1 (22.10.2026)

> ⚠️ **Bitte diese Version einmal von Hand installieren** (Installer `…-setup.exe` oder ZIP), wenn du 1.15.0 oder
> 1.16.0 nutzt: Deren Update-Funktion installiert nichts (siehe unten). Ab 1.16.1 funktioniert das Update aus der App.

- **Automatisches Update repariert:** Die App startete das Update-Programm mit einer Windows-Option, bei der
  Windows PowerShell sofort beendet, ohne das Skript auszuführen – das Update meldete keinen Fehler, die alte
  Version blieb. Betroffen: alle Updates aus der App bis einschließlich 1.16.0. **Wer 1.15.0 oder 1.16.0 nutzt,
  muss diese Version einmal von Hand installieren** (Installer oder ZIP); danach funktioniert das Update aus der App.
  Ein neuer Test startet das Update-Programm genau wie die App und prüft, dass das Skript wirklich läuft.
- Update-Prüfung bei **jedem Start** (bisher höchstens einmal am Tag): Wurde kurz vor einer Veröffentlichung geprüft,
  blieb die neue Version bis zu 24 Stunden unsichtbar (so bei 1.16.0). Während die App läuft, weiter einmal täglich.
- Messung ohne A2L (`validate_pair DATEI.bin --family …`): Kennung, Funde je Konfidenz und Laufzeit; Familie wird
  „experimentell“, nie „validiert“. Ergebniszeilen heißen nach Familie und Hash, nicht nach dem Dateinamen.
- Signaturschlüssel-Erzeugung gibt Pfad und Inhalt der Schlüsseldatei nicht mehr aus (CodeQL-Hinweis).
- README mit englischer Kurzfassung.

## 1.16.0 (22.10.2026)

**Kennfelderkennung** (alt → neu, gleiche Referenzen und gleiche Messmethode; *Test* = nie zum Einstellen verwendet)
- Siemens MSD85 · *Test*: exakt 148 → **279** von 1026, Präzision 74 → **81 %**.
- Siemens MSD80 · *Test* (6 Stände, davon 4 neu als Testpaare): exakt 133–143 → **217–224** von 864, Präzision 77–78 → **81–82 %**.
- Bosch EDC16C35 / EDC16C31: exakt 111 → **283** / 123 → **272**, Präzision 66 → **81 %** / 71 → **82 %**, Abdeckung 80 / 84 %.
- Bosch EDC17CP09: exakt 157 → **463** von 703, Präzision 71 → **85 %**; BMW ME9.2.1 109 → 170, ME9 41 → 98; BMW MSS54 69 → 97.
- Bosch MED17.1.62 (6 Stände, Teil-XDF): exakt 49–64 → 121–145.
- Kopf-Datensätze (Anzahl, Achsen, Werte) werden auch mit flachen oder groben Werten erkannt; Größe und Achsen belegt
  der Kopf (eigene Evidenzklasse `header:nxny:shape`, gemessen 98 % Treffer). Verrauschte Datensätze nur innerhalb einer
  Kette direkt aneinanderliegender Datensätze. Gelockerte Achsenregel nur bei 16-Bit-Zählern: auf Zufallsdaten,
  komprimierten und gelöschten Daten 0 Kandidaten (Negativkontrolle, 13 Dateien).
- Belegte Funde (Kopf-Datensatz, Code-Verweis, Deskriptor) gewinnen Überlappungen gegen reine Glattheits-Kandidaten –
  außer ihr Kopf liegt im Inneren einer früher beginnenden Tabelle – und werden nicht mehr vom Ergebnislimit abgeschnitten.
- Vorzeichen: bei gleich guter Lesart wird s16 nur gewählt, wenn die Bytes negative Werte enthalten.
- Konfidenz neu kalibriert, nur auf Entwicklungs- und Trainingspaaren (Testdaten nicht mehr in der Kalibrierung).

**Roadmap mit Clips**
- Jede neue Funktion in der Roadmap mit kurzem GIF-Clip und Version (wie bei Feature-Listen kommerzieller Editoren).
  Die Clips sind echte Aufnahmen der App: `tools/feature_clips.py` bedient das Hauptfenster offscreen, zeichnet
  Mauszeiger und Klicks ein und schreibt GIFs mit einem eigenen Encoder (`tools/gif_writer.py`, nur NumPy).
- Vorführdatei `core/showcase.py`: synthetische Kopf-Datensätze, keine Herstellerdaten.

**Englische Oberfläche**
- Komplette Oberfläche auf Englisch: Menüs, Werkzeugleiste, Dialoge, Meldungen, Statuszeile, Kennfeldliste, Prüfberichte.
  Auswahl unter *Einstellungen → Sprache / Language* (Standard: Systemsprache, deutsche Systeme bleiben deutsch).
- Auch gezeichnete Ansichten (Heatmap, 3D, Kurven, Speicheratlas) und zusammengesetzte Statuszeilen
  („16 × 16 · u16 · Unbekannt“) werden übersetzt.
- Übersetzungskatalog `recognition/data/i18n/en.json` (1792 Texte); `tools/i18n_extract.py` sammelt neue Texte aus dem
  Quellcode, ein Test verhindert unübersetzte Texte. Auswahlfelder zeigen Englisch, Projekte und Programmlogik bleiben
  sprachunabhängig.

**Rechtlich saubere Referenzdaten**
- Recherche nach rechtmäßig verfügbaren Original/Definition-Paaren für MD1, MG1, Simos, SID, MED17.5/17.7: keine gefunden
  (öffentliche Uploads Dritter ohne Lizenz wurden nicht heruntergeladen; Begründung in docs/ECU_SUPPORT.md).
- Neu: `tools/tunerstudio_image.py` – Kalibrierabbild + vollständige Referenz aus TunerStudio-Definition (.ini) und
  Abstimmung (.msq) für offene Steuergeräte (Speeduino, rusEFI, MegaSquirt); sichere Ausdrucksauswertung ohne `eval`,
  versionsgenaue Definition wird erzwungen.
- Speeduino gemessen (14 offizielle Abstimmungen, GPL-2.0/CC BY-NC 4.0): ohne Definition nur 0–2 von 18–20 Tabellen
  exakt – Tabellen liegen vor ihren Achsen ohne Anzahl-Kopf. Ein Scanner dafür wurde gebaut, gemessen und verworfen
  (auf anderen Familien hunderte Fehlfunde). Status „teilweise“.
- Unterstützungsmatrix: „validiert“ verlangt jetzt zusätzlich ≥ 20 % exakt gefundene Referenztabellen; Siemens MS45
  und MS42 stehen damit ehrlich auf „teilweise“.

**Neue Steuergeräte-Familien validierbar machen**
- Identifikation erkennt zusätzlich Klartext-Kennungen von Continental/Siemens (Simos, SID, MSV, MSD) und MD1/MG1;
  auf den 27 Referenzdateien keine falsche Familie. Matrix-Zuordnung fällt auf die übergeordnete Familie zurück
  (SIMOS18.1 → Simos 18).
- Neu: `tools/validate_pair.py` – ein Befehl misst für ein Original + passende A2L Kennung, exakte Kennfelder, Typ,
  Achsen, Präzision und Fehlfunde und schreibt eine Ergebniszeile; `support_matrix` übernimmt sie (auch für Familien
  ohne bisherige Messung). MD1, MG1, Simos, SID, MED17.5/17.7 bleiben **nicht validiert**, bis echte Paare gemessen sind.

**Vertrauen: signierte Updates**
- Ed25519-Signaturen nach RFC 8032 (reines Python, gegen die RFC-Testvektoren geprüft, keine neue Abhängigkeit).
- Release-Workflow signiert ZIP und Installer, sobald das Secret `UPDATE_SIGNING_KEY` existiert; ist ein öffentlicher
  Schlüssel im Repository, fehlt aber das Secret oder passt es nicht, bricht der Release ab.
- Die App verlangt eine gültige Signatur, sobald ein öffentlicher Schlüssel eingebaut ist – geprüft wird **vor** dem
  Download, gebunden an Dateiname und SHA-256. Einrichtung: `docs/RELEASE.md` → „Signierte Updates einrichten“.

**Prüfsummen** (neu: *Werkzeuge → Prüfsummen-Tabellen der Datei prüfen / korrigieren …*)
- Selbstbeschreibende Prüfsummen-Tabellen (Start, Ende, Wert, ~Wert) werden gefunden; ein Block gilt nur als bewiesen,
  wenn ein Verfahren den gespeicherten Wert am **unveränderten Original exakt** reproduziert (Basisadresse, Byte-Reihenfolge
  und Verfahren kommen aus der Datei, nicht aus einer Familienliste).
- Gemessen an Originaldateien: ME7.5 (2 Stände) 68/68 und 70/70 Blöcke, ME7 Volvo 51/52 und 67/68, MED9 66/68, ME9 63/63
  (32-Bit-Wortsumme). EDC16C31/C35 und EDC17CP09: Die gefundenen Einträge sind offenbar keine Prüfsummen
  (Füllmuster, unplausible Bereiche); kein Verfahren reproduziert sie – keine Korrektur.
- Korrektur mit Byte-Vorschau, verketteter Blöcke in mehreren Durchgängen, Endprüfung aller Blöcke, sonst Rücknahme;
  rückgängig machbar. Prüfbericht vor dem Export warnt bei falschen Tabellen-Prüfsummen. Signaturen (z. B. RSA) und
  weitere ECU-Prüfungen sind nicht abgedeckt – keine Flashfreigabe.

**Arbeitsoberfläche**
- Hinweisbalken nach dem Öffnen: erkanntes Steuergerät mit Fundstelle und gemessener Unterstützungsstatus
  (z. B. „Bosch EDC17CP09 … validiert – 463 von 703 Kennfeldern exakt, Präzision 85 %“), Knopf zur Matrix.
- Kennfeldkatalog: Filter nach gemessener Konfidenz (gesichert / wahrscheinlich / Vermutung / geprüft bzw. aus Definition).
- Tastenkürzel: Strg+G war doppelt belegt; Funktionsgraph jetzt Strg+Umschalt+U (ein Test verhindert Doppelbelegungen).

**ORI/MOD-Vergleich**
- Neuer Reiter **„Außerhalb bekannter Kennfelder“**: geänderte Bereiche, die zu keinem Katalog-Kennfeld gehören
  (zusammengefasst bei Lücken bis 16 Byte, größte zuerst), Doppelklick springt zur Stelle – dort stecken oft
  unbekannte, aber angepasste Tabellen.
- Neuer Reiter **„Differenz-Heatmap“**: Änderung je Zelle (MOD − ORI, roh) für das gewählte Kennfeld, rot höher, blau niedriger.

**Kennfeldnamen aus Schwesterständen** (neu: *Werkzeuge → Softwarestände: Namen aus Schwesterstand übernehmen …*)
- Namen und Layouts einer Definition (XDF/A2L/RomRaider/CSV) werden auf einen verwandten Softwarestand ohne Definition
  übertragen: Ausrichtung über Anker, die in beiden Dateien genau einmal vorkommen; Vorschlag nur mit Beleg am Zielort
  (identisch · gleicher Kopf · ähnliche Werte · gleiche Umgebung), immer ungeprüft.
- Gemessen gegen die eigene XDF des Zielstands (`tools/name_transfer_benchmark.py`): MED17.1.62 404A/H/L, 5 Richtungen,
  60–80 % der gemeinsamen Namen übertragen, davon **92–96 % richtig** (über gleiche Adresse allein: 6 %); MSD80-Schwesterstände
  99 % übertragen, 100 % richtig; nicht verwandte ME7.5-Stände: 14 von 110 übertragen (Zurückhaltung statt Raten).
- Kein Funktionsklassifikator: Namen kommen nur aus einer Definition, nicht aus einem Modell.

**Kennlinien** (neu: Kennlinien-Datensätze `n, X[n], W[n]`, z. B. Bosch Cur_Xs16Ws16; 1D exakt, alt → neu)
- *Test:* MSD85 642 → **1128**, MSD80 439 → **839**, EDC16C35 562 → **942**, EDC16C31 544 → **943** (Präzision 1D 89–96 %).
- *Entwicklung:* EDC17CP09 946 → **1668** (93 %), ME9.2.1 385 → 597, ME9 205 → 271, MS45 176 → 200; 2D-Werte unverändert.
- Nur in Datensatz-Ketten, an geraden Adressen und in der Byte-Reihenfolge, die die Kennfeld-Datensätze der Datei
  dominiert; Achsenketten (Siemens MS4x) werden nicht als Kennlinie gelesen. Eigene Evidenzklasse `curve:record`
  (gemessen 92 % Treffer). Negativkontrollen weiterhin 0 Kandidaten.

**Geschwindigkeit** (gleicher Rechner, 16 Kerne; Ergebnisse bitgenau gleich, per Vergleich geprüft)
- Kennfeldsuche nutzt mehrere CPU-Kerne: Zeilenabstands-Suche je Datenbereich und Lesart in eigenen Prozessen,
  Datensatz- und Raster-Suche laufen gleichzeitig dazu. EDC17CP09 (2 MB) 33 → **10 s**, MED17.1.62 25 → **7 s**,
  EDC16C31 (4,6 MB) 22 → **11 s**, MSD85 12 → 7 s. Kleine Dateien (< 256 KB Daten) bleiben einkernig.
- Mehrere Prozesse nur, wenn ein geschützter Einstiegspunkt sie einschaltet (App, Benchmark);
  `ECU_STUDIO_WORKERS=1` erzwingt einen Kern. Abbrechen verwirft noch nicht gestartete Teilaufgaben.
- Datensatz-Suche: vektorisierter Vorfilter und Achsenprüfung ohne NumPy-Overhead (2 MB: 1,7 s statt mehrere Sekunden).

**Steuergeräte-Identifikation und Unterstützungsmatrix**
- Neu: Kennungen aus der Datei mit Fundstelle – Bosch-EPK, Hardware-/Softwarenummer, VAG-Teilenummer, Siemens-Hardware;
  widersprüchliche Angaben werden als „mehrdeutig“ gemeldet.
- Neu: **Hilfe → Unterstützte Steuergeräte …** mit Status (validiert / teilweise / experimentell / nicht validiert),
  gemessenen Softwareständen, Kennzahlen und benötigten Dateien; Datei-Info zeigt Kennung und Status der geladenen Datei.
- `tools/support_matrix.py` erzeugt Matrix und docs/ECU_SUPPORT.md aus Benchmark-Ergebnissen; `benchmark_suite` misst
  zusätzlich den exakten Datentyp (Breite, Byte-Reihenfolge, Vorzeichen).

- Neu: [ROADMAP.md](ROADMAP.md) – in Entwicklung, geplant, wartet auf Referenzdaten, bewusst nicht geplant; Kurzfassung in der README.
- `docs/KONKURRENZANALYSE.md` heißt jetzt `docs/OPEN_SOURCE_VERGLEICH.md` und ist auf dem aktuellen Stand (veraltete Lücken und die `.ols`-Entscheidung korrigiert).
- Repository aufgeräumt und neu gegliedert: `examples/` in `demo/`, `checksum/`, `memory/`, `holdout/`, `templates/` mit Übersicht; `docs/README.md` als Doku-Index; Paketdateien (`launcher.py`, gesperrte Abhängigkeiten) nach `packaging/`; Testdateien mit sprechenden Namen statt Versionsendungen; 59 alte Berichte aus `docs/history/` entfernt (in der Git-Historie bis v1.15.0).
- Versehentlich committeter Test-Zwischenordner (mit Kopien von `cmd.exe`) aus der gesamten Historie entfernt; neue Repository-Tests verhindern Programmdateien, Archive, Firmware außerhalb von `examples/` und lokale Pfade im Repository.
- Hinweise beim Öffnen von ZIP-, HEX- und S19-Dateien nennen jetzt die tatsächlichen Menüpunkte.
- README neu gestaltet: Banner, Inhaltsübersicht, Installation in drei Schritten, Funktionsübersicht, Erkennungsgüte, Steuergeräte-Tabelle mit Status, Ablaufdiagramm, Sicherheitshinweis.
- Neu: [docs/PROGRESS.md](docs/PROGRESS.md) – Fortschritt der Kennfelderkennung je Meilenstein und Steuergerät; jeder Stand wurde aus der Git-Historie neu gemessen, mit denselben Referenzen und derselben Messmethode.
- **Vorherige Version wiederherstellen** (Einstellungen): tauscht die vom Updater angelegte Sicherung mit der aktuellen Version, Selbsttest, bei Fehlschlag zurück; die ersetzte Version bleibt als Sicherung (Updater-Modus `-Restore`, getestet: hin, zurück, defekte Sicherung, keine Sicherung).
- **Update-Praxistest vor jeder Veröffentlichung:** Der Release-Workflow aktualisiert auf Windows Server 2022 und 2025 das zuletzt veröffentlichte Release mit dessen eigenem Updater, prüft Oberfläche, Wiederherstellen und Installer; nur bei Erfolg wird veröffentlicht.
- Hinweis zur Windows-SmartScreen-Warnung (nicht code-signiert) in README und automatisch in jedem Release-Text; im Update-Fenster wird dieser allgemeine Teil ausgeblendet.

## 1.15.0 (21.10.2026)

**Installation und Updates**
- Windows-Paket ohne Python: ZIP entpacken und `ECU-Studio-AI.exe` starten, oder Installer mit Startmenü-Eintrag und Deinstallation.
- Automatische Update-Prüfung (abschaltbar unter Einstellungen) mit geprüftem Download, Sicherung der alten Version und automatischer Wiederherstellung bei Fehlern.

**Kennfelderkennung** (gemessen gegen Hersteller-A2L)
- Bosch EDC17CP09: exakt erkannte Kennfelder 46 → 157, Präzision 62 → 71 %.
- Siemens MSD80/MSD85 (unabhängige Testdaten): 91–96 → 133–148 exakt.
- Achsen gespeicherter Datensätze werden als eigene Kandidaten gemeldet (85–92 % exakt).
- Denso/SH-2 (Subaru), ME7.5-Speicherbasis, 68k-Verweise (GM) neu; schnellere Suche.

**Definitionen und Sicherheit**
- A2L-Datensätze mit gespeicherten Achsen werden importiert; Software-Kennung (EPK) wird geprüft, auch bei Segmentkopplung.
- Flash-Preflight prüft jede geänderte Byteposition und Zwillingskennfelder auf gleiche Änderung; Prüfsummen, Preflight und Flashvalidierung werden getrennt ausgewiesen.
- Checksummen: weitere Verfahren, Korrektur mit Byte-Vorschau, Suche unbekannter Prüfsummen-Layouts.
- WinOLS-Projekte (.ols/.kp) werden klar abgewiesen statt als Rohdatei geöffnet.

Unterstützte Steuergeräte und Messwerte: docs/ECU_SUPPORT.md. Keine Flashfreigabe – geänderte Dateien vor dem Flashen mit einem geeigneten Werkzeug prüfen.

## Entwicklungsverlauf zu 1.15.0 (18.–21.10.2026)

- Neue rasterfreie Strukturerkennung (`core/structure_scan.py`): Spaltenzahl und Zeilenzahl werden aus der Datenwiederholung abgeleitet statt aus festen Rastern (8×8, 16×16 …); 8/16 Bit, Little/Big Endian, robuste Ausreißer-Prüfung.
- C16x-Code-Referenzen (Seite+Offset-Ladebefehle) als exakte Start-Hinweise; trennt lückenlos gepackte Kennfelder. Auf MS43 nachgewiesen, auf MS42 ohne Wirkung (andere Adressierung).
- Blind gemessen gegen XDF-Referenzen (`tools/structure_benchmark.py`, nur Geometrie): MS43 430069 Trefferquote 4,5 % → 47 %, exakte Layouts 1 → 88; MS42 0110C6 13 % → 56 %, exakt 5 → 24. Präzision MS43 71 % → 70 %, MS42 72 % → 58 %.
- Bekannte Grenzen: monotone Ebenen ohne Zeilenumbruch-Sprung (z. B. MAF-Raster) und doppelte Spaltenzahl bei gleich großen Nachbarzeilen; Laufzeit 4–8 s statt ~1 s. `structure_limit=0` stellt das bisherige Verhalten her.
- Weiterhin keine Funktionsnamen oder Einheiten aus Rohdaten; Kandidaten bleiben „Unbekannt“ und ungeprüft.
- Achsen-Erkennung (`core/axis_arrays.py`): Stützstellen-Arrays mit vorangestellter Anzahl (8-Bit-Anzahl + 8-Bit-Werte, 16-Bit-LE-Anzahl + 16-Bit-Werte), nur in Ketten benachbarter Arrays. Gegen XDF: MS43 98 % gefunden bei 97 % Präzision, MS42 98,5 % bei 97 %. Achsen erscheinen als 1×n-Kandidaten.
- Achsen-Zuordnung über den Code (MS43: Y-Achse, X-Achse, dann Kennfeld werden nacheinander geladen): Größe und Rohachswerte verankerter Kennfelder kommen aus den Achsen; Kennlinien (eine Achse) werden als 1×n erkannt. Code-Verweise nur noch aus direkt benachbarten Seite/Offset-Befehlen.
- Neuer Stand MS43 (2D ≥ 4×4): Trefferquote 47 % → 68 %, exakte Layouts 88 → 197, Präzision 70 % → 77 %; 1D (Achsen/Kennlinien) 615 exakt bei 96,5 % Präzision. MS42: 2D unverändert 56 %, Präzision 58 % → 70 %; 1D 398 exakt bei 97 %. Benchmark bewertet 2D und 1D getrennt.
- Kennfelder mit zwei vom Code geladenen Achsen passieren die Oberflächen-Glattheitsprüfung auch flach/grob (die Achsen belegen die Form).
- Dateien ohne bekanntes Profil (`core/data_regions.py`): Code/Daten-Trennung über den Anteil kleiner Nachbardifferenzen je Block (128/256 Byte). Kandidaten, die nur auf Glätte beruhen, müssen überwiegend in Datenblöcken liegen. Simuliert durch Scan der ganzen MS42/MS43-Datei ohne Kalibrierfenster: 2D-Präzision MS42 38 % → 61 %, MS43 69 % → 74 %, ohne Verlust an Trefferquote. Für Carrera/RS 235/ARAP/Clio gibt es keine Referenz; dort ungemessen.
- Unbekannte Dateien: Zeilenabstand-Suche nur noch in Datenbereichen (1-MB-ME7: 45 s → 17–25 s). Vorzeichen-Ansichten `s8`/`s16` (Bosch-ME7-Zündkennfelder). Bosch ME7 (Volvo, öffentliche XDFs) als dritte Referenzfamilie: Trefferquote 5–10 % → 48–66 %, exakte Layouts weiterhin selten (2–6) – nächste Baustelle.
- Bosch ME7: Lookup-Aufrufe (`MOV R12/R13` = Kennfeld, `MOV R14/R15` = Achsdaten mit Anzahl-Präfix) liefern Start, Spaltenzahl und X-Achse; die Zeilenzahl kommt aus der Folgeachse oder der Datenanpassung (glattere Lesart gewinnt). 103–123 Kennfelder je Datei werden so im Code gefunden. Gegen die (unvollständigen) XDFs: Trefferquote 48–66 % → 54–71 %, exakte Layouts 2–6 → je 6. MS43/MS42 unverändert. Über den Code gefundene Achsen erscheinen auch ohne Kette als Achsen-Kandidaten (auch mit Vorzeichen).
- Kalibrierte Konfidenz (`core/confidence.py`, `tools/calibrate_confidence.py`): gemessene Trefferquote je Evidenzklasse (MS43+MS42): Code-Verweis+Achsen 100 % (n=227), Code ohne Achsen 97 %, Achsen-Arrays 97 % (n=1020), Code-Kennlinie 91 %, nur Datenglätte 30 %, altes Raster 27 %. Stufen gesichert/wahrscheinlich/Vermutung, unter 20 Beispielen „nicht kalibriert“; farbiger Punkt im Katalog.
- Flash-Preflight (`core/preflight.py`, Datei → Flash-Preflight, automatisch beim Export): Checksummenstatus, Änderungen im Programmcode, unveränderte Zwillinge/Überwachungskopien, nicht mehr aufsteigende Achsen, ungewöhnliche Sprünge, Änderungen außerhalb von Kennfeldern; Ampel mit Begründung.
- Funktionsgraph (`core/function_graph.py`, Werkzeuge → Funktionsgraph): Kennfelder je lesender C16x-Routine und mit gemeinsamen Achsen. MS43: 95 Gruppen, 594 Kennfelder, im Mittel 73 % der Mitglieder mit gleichem Funktionsstamm (z. B. Lambdaregelung, VANOS, Überwachung).
- Signal-Tracing (`core/signal_trace.py`): RAM-Eingänge vor jedem Kennfeldzugriff. MS43-Prüfung gegen Achsnamen: Ansauglufttemperatur 100 %, Kühlmitteltemperatur 80 %, Luftmasse 40 %, Drehzahl 31 % (je bei 0–8 % der anderen Kennfelder).
- Achsen-Semantik (`core/axis_semantics.py`): Skalierungshypothesen mit Rundheitskriterium; MS43 58 % erster Vorschlag, 78 % unter den ersten drei (nur MS43 messbar). Nur Hinweistext, keine automatische Einheit.
- Weitere Prozessoren (`core/cpu_refs.py`): 68HC11 (`LDX/LDY #`) und 8051 (`MOV DPTR,#`) mit automatischer Speicherbasis (HC11 über Reset-Vektor). Erkannt: ARAP/Clio HC11@0xC000, RS 235 HC11@0xE000. Diese Verweise bestätigen nur datenbasierte Kandidaten (eigene, nicht kalibrierte Evidenzklasse).
- CI: Zeilenenden der per Git-Hash festgenagelten Daten (`recognition/data/**`) werden nicht mehr umgewandelt (Ursache des fehlgeschlagenen GitHub-Laufs).
- Neue Referenzdaten (nur lokal genutzt, nicht im Repository): TunerPro Porsche/Renault/Peugeot (8-Bit), Hyundai SIM2K (TriCore, 9 Paare), BMW MSS54 (68k, Teil-Dumps), Subaru 5EAT.
- XDF-Textformat 1.x (`read_legacy_xdf`) und tolerantes XML (Latin-1-Zeichen, unmaskiertes `&`): Porsche- und alle Hyundai-XDFs sind jetzt lesbar.
- Achsen-Arrays nur noch in Ketten ab 4 Arrays: MS43/MS42 behalten 592/398 echte Achsen (Präzision 97,8 %/99,7 %), 75 Zufallsachsen auf alten 8-Bit-Steuergeräten entfallen. Vorzeichen-Lesart nur noch bei tatsächlich negativen Werten.
- Lernmodell für Datenmuster-Funde (`core/candidate_features.py`, `core/candidate_model.py`, `tools/train_candidate_model.py`): logistische Regression als JSON, 2684 gelabelte Kandidaten aus vier Familien. Familienweise geprüft (Familie beim Training ausgelassen): Präzision bei 80 % Trefferquote Hyundai 14 %→34 %, MSS54 7 %→32 %, alte 8-Bit 5 %→35 %, Siemens 29 %→50 % (AUC 0,83–0,92). Kandidaten mit Score < 0,042 (gemessen 0,4–0,7 % Treffer) werden ausgeblendet. MS43/MS42: Präzision 76 %→80 % bzw. 67 %→72 %, exakte Layouts unverändert.
- Konfidenz je Steuergerätefamilie kalibriert (MS43, MS42, unbekannte Dateien): z. B. Achsen-Arrays bei Siemens 98–100 %, bei unbekannten Dateien 18 %; Achsen-Header (nx,ny,X,Y,Z) bei unbekannten Dateien 87 %. XDF-Achsadressen zählen als Referenzobjekte.
- Offen: Code-Verweise für TriCore (Hyundai) und 68k/CPU32 (MSS54) – Daten werden dort über Basisregister adressiert; Laufzeit bei 2,6-MB-Dateien ~100 s.
- Oberfläche: Farbskala kalt→heiß für Heatmap (mit Werten, Achsen, Legende), Tabelle (Zellen eingefärbt, Nachkommastellen nach Skalierung) und 3D (gefüllte Fläche); eigene Liniensymbole in der Werkzeugleiste; überarbeitetes Hell/Dunkel-Theme. `tools/screenshot.py` rendert die Oberfläche offscreen.
- Repository: historische Berichte nach `docs/history/` (inzwischen entfernt, in der Git-Historie bis v1.15.0), neue README, `.gitignore`/`.gitattributes` (keine Firmware, keine Build-Artefakte), GitHub-Actions-Workflow für pytest.
- Neue Referenzfamilien (öffentliche BIN/XDF-Paare, nur lokal genutzt): VAG ME7.5 (06A906032HS, 8E0909518AK), Opel E78 (PowerPC), GM P01 (68k), Volvo M4.4 (8051), Peugeot IAW 8P (XDF selbst spekulativ, nicht belastbar), Subaru 5EAT Denso (SH-2).
- C16x-Speicherbasis automatisch (`c16x_base`, Abstimmung über Lookup-Aufrufe mit gültiger Achse): VAG ME7.5 liegt bei 0x800000. ME7-Datensätze mit vorangestelltem Kopf (`[nx][ny][X][Y][Z]`, Kennlinien `[n][X][Z]`) werden an Code-Verweisen gelesen. VAG 06A906032HS: 2D exakt 16 → 50, Kennlinien exakt 5 → 132, Präzision 38 % → 46 %; 8E0909518AK: 2D exakt 16 → 37, Kennlinien 13 → 41.
- 68k-Absolutoperanden (`abs.L`, `#imm.L`, `m68k_targets`) als verankernde Code-Verweise; Kennlinien ohne Achsenkopf aus dem Abstand zweier referenzierter Adressen (`gap_curve`). GM P01: Trefferquote 21 % → 35 %, 2D exakt 1 → 10, Kennlinien 0 → 21. PowerPC (Opel E78) wird zu Recht nicht als 68k erkannt.
- Denso/SH-2-Beschreibungsblöcke (`pointer_descriptors`: Anzahl X/Y, Zeiger auf X-, Y-Achse und Daten, Typ-Byte; eigene Evidenzklasse `pointer:descriptor`): Subaru 5EAT Denso (9 ROMs) Trefferquote 35–53 % → 93–100 %, exakte Layouts 15–27 → 147–178. Die RomRaider-Definition ist eine Auswahl (147–183 von 250–317 Blöcken je ROM), daher keine Kalibrierung dieser Klasse (Untergrenze 58 %). Blöcke mit Typ 0 bleiben aus (Definition dort widersprüchlich). Auf allen anderen Familien kein einziger Fehltreffer.
- Mustersuche gebündelt und vektorisiert, identisches Ergebnis: MS43 14,5 → 6 s, 3-MB-Opel 67 → 32 s. 2D-Kennfelder und Kennlinien haben getrennte Ergebnisbudgets. Breitere Spaltenbereiche (bis 40, 17/33) gemessen und verworfen (MS42 exakt 22 → 15/18).
- Konfidenz neu kalibriert (MS43, MS42, Hyundai ×2, MSS54): Code-Kennlinie mit Achse 99 % (n=159), nur Datenmuster 19 % (n=732). Benchmark liest auch RomRaider-XML.
- Fehler behoben: Denso-Achsprüfung rechnete Differenzen vorzeichenlos (5 − 10 = 251 bei u8, 65531 bei u16), fallende oder zickzackförmige Achsen galten als aufsteigend. Jetzt mit breitem Datentyp; Regressionstests scheitern am alten Code. Messwerte unverändert (Subaru-Achsen sind Float).
- Flash-Preflight prüft jede geänderte Byteposition einzeln, ermittelt aus den Bytes selbst (nicht aus dem Bearbeitungsprotokoll). Behoben: Ein Änderungsbereich, der ein Kennfeld oder einen Datenblock nur berührte, verdeckte seine Bytes im Programmcode; über das Kalibrierfenster hinausragende Bereiche meldeten falsche Längen; mehr als 10 Code-Bereiche wurden stillschweigend abgeschnitten (jetzt mit Gesamtzahl). Ungeprüfte automatische Kandidaten entschuldigen keine Änderungen im vermuteten Code (gelb). Neues `checks_passed`: nur bei Grün UND verifizierten deklarierten Prüffeldern – ausdrücklich keine Flashfreigabe, da Profile unvollständig sein können; Bericht und Statusleiste sagen sonst „nicht flashbereit“. Prüfsummen werden auch bei unveränderter Datei geprüft.
- Checksummen: CRC-16/CCITT, 16/32-Bit-Wortsummen (BE/LE), 32-Bit-Doppelwortsummen, Einer-/Zweierkomplement, mehrere Teilbereiche je Prüffeld; gegen veröffentlichte Prüfwerte getestet. Verkettete oder überlappende Prüfbereiche werden abgelehnt. Korrektur vorbereitet: `plan_checksum_correction` verweigert, wenn das geprüfte Profil schon am Original nicht stimmt; `apply_checksum_correction` schreibt nur einen aktuellen Plan und setzt zurück, falls danach nicht alle Prüffelder stimmen. Noch nicht in der Oberfläche.
- Fehlalarm-Messung auf Daten ohne Kennfelder (Zufall, komprimiert, gelöscht): 0–5 Kandidaten, keiner höher als „Vermutung“.
- Laufzeit: Behoben, dass eine leere Datenbereichsliste (Datei ohne erkennbare Daten) die Mustersuche über die ganze Datei auslöste. Achsensuche vektorisiert, Fenster-Statistiken in O(n), Überlappungsprüfung per Binärsuche – alle Ergebnisse identisch (Regression über 11 reale Paare). 2 MB Zufallsdaten 38 → 7,5 s, gelöschter 512-KB-Flash 6 → 1,4 s, MS43 6,0 → 4,5 s, ME7 19 → 14 s.
- CI: Workflow mit minimalen Rechten (`contents: read`, `persist-credentials: false`; CodeQL `actions/missing-workflow-permissions`).
- Referenzen korrigiert: Die Opel-E78-XDF ist selbst das Ergebnis einer Tabellensuche (Einträge „Candidate…“, „FloatVector…“) und wird wie Peugeot IAW nicht mehr als Messwert geführt. Weder klassische PowerPC-`lis`/`addi`-Paare noch 32-Bit-Zeiger treffen ihre Adressen.
- Neue Referenzen (nur lokal): Bosch MED17.1.62 (6 Stände, XDF), MED9, BMW ME9 und ME9.2.1 und Siemens MS45 mit **Hersteller-A2L** (TracqiTechnology/MxT, Apache-2.0; MadScientist789/BMW-XDFs-1).
- A2L: RECORD_LAYOUT nach ASAP2 (NO_AXIS_PTS, AXIS_PTS, FNC_VALUES ROW/COLUMN_DIR, Ausrichtung aus MOD_COMMON, STD/COM/FIX_AXIS, AXIS_PTS-Objekte); Anzahl wird aus der Datei gelesen und gegen die A2L-Höchstzahl geprüft. Vorher wurden echte Bosch-/Siemens-A2L zu 0 % verlinkt, jetzt ME9 2733/2733, ME9.2.1 6147/6147, MS45 4673/4701. Linearer RAT_FUNC wird umgerechnet. `suggest_anchor` bestimmt die Speicherbasis aus der Firmware und lehnt nicht passende A2L ab (ME7.2 X5: 76–80 % statt 100 %). Behoben: A2L mit in cp1252 undefinierten Bytes brach ab; `COM_AXIS` ohne Datei wurde mit der Höchst- statt der echten Stützstellenzahl verlinkt.
- Kopf-Datensätze (nx, ny, X, Y, Z) bis 200 statt 55 je Datei: gegen vollständige A2L ME9 exakt 20 → 38 (Präzision 45 → 50 %), ME9.2.1 29 → 56 (62 → 63 %), MS45 21 → 28 (64 → 67 %); VAG 06A906032HS 50 → 59; MS43/MS42/Fehlalarme unverändert.
- Checksummen-Suche (`core/checksum_search.py`, `tools/checksum_search.py`, Idee aus UniversalPatcher): Bereiche × Verfahren gegen einen gespeicherten Wert, mit erwarteter Zufallstrefferzahl, Bestätigung auf weiteren Dateien und Profil-Entwurf mit `reviewed: false`. Bisher nur synthetisch geprüft.
- Checksummen-Korrektur in der Oberfläche (Werkzeuge → „Checksummen korrigieren (mit Vorschau)“ und im Prüfbericht): zeigt jedes zu schreibende Byte, Standard „Nein“, rückgängig machbar, Hinweis „keine Flashfreigabe“.
- Windows-Build: eigenes `.venv-build` mit CPython 3.13 x64 (die portable Laufzeit bündelt python313), Versionsprüfung vorab; `build_release.ps1` mit UTF-8-BOM (Umlaute unter PowerShell 5.1).
- Konkurrenzanalyse in `docs/KONKURRENZANALYSE.md` (ZedSuite, romHEX14, bimmerstein, RomRaider, UniversalPatcher, MxT, tune-editor, xdfkit, medc17-checksum-tool).
- Zwillingskennfelder: Eine identische Kopie gilt nur noch als angepasst, wenn sie **genau gleich** geändert wurde (vorher reichte ein beliebiges geändertes Byte); abweichende Anpassung ist rot mit Anzahl abweichender Byte. Ähnliche Kennfelder, die an verschiedenen Stellen geändert wurden, sind gelb. Paare werden nur einmal gemeldet.
- Prüfstatus in drei getrennten Stufen: Prüfsummen (deklarierte Prüffelder) · Preflight · Flashvalidierung (immer „nicht durchgeführt“, `flash_validated = False`).
- A2L-Identität: `MOD_PAR EPK` an `ADDR_EPK` wird mit der Datei verglichen; bei abweichender EPK wird nichts verknüpft. A2L ohne EPK werden als „Softwarestand nicht belegt“ gekennzeichnet. **Behoben:** Bei Segmentadressierung wurde die EPK gar nicht geprüft; `ADDR_EPK` wird jetzt über dieselbe Segmenttabelle aufgelöst, eine abweichende EPK lehnt die Verknüpfung auch dort ab, und eine Segmenttabelle ohne `ADDR_EPK` erzeugt eine Warnung statt stiller Freigabe. Ohne Dateidaten wird ausdrücklich „EPK nicht geprüft“ gemeldet. Der A2L-Dialog nutzt jetzt die Datensatz-Auswertung (vorher nur einfache Wertefelder: ME9 0 → 2612 verknüpfbare Kennfelder) und bestimmt die Basis auf Knopfdruck aus der Firmware.
- Dateiformate ehrlich abgewiesen statt roh geöffnet: WinOLS-Projekt (.ols), WinOLS-Mappack (.kp), ZIP, ELF/EXE, HEX/S19 (Hinweis auf den Speicherabbild-Import), Definitionsdateien. Keine der 214 vorhandenen Referenz-BINs wird fälschlich abgewiesen.
- Inhaltsgleiche Kennfelder (Dubletten/Überwachungskopien) werden im Katalog vermerkt (`map_groups.content_twins`); MS43: 22 Gruppen unter den Funden, 87 XDF-Kennfelder in 32 Gruppen.
- **Portabler Windows-Build behoben:** Die EXE startete gar nicht (`PySide6.QtSvg` fehlte im Paket, seit die Werkzeugleisten-Symbole SVG nutzen). Benötigte Qt-Module werden jetzt aus den Imports abgeleitet und vor dem Bau geprüft. In frischer `.venv-build` (CPython 3.13): 372 Tests bestanden, Paket gebaut, EXE-Selbsttest bestanden.
- `docs/ECU_SUPPORT.md`: gemessene, unvollständig gemessene und nicht unterstützte ECU-Varianten mit konkreten Dateien (MED17-Dumps: 8V0907404A/E/H/J, 8S0907404G/L). EDC17, MD1, MG1, Simos 18/19: keine frei verfügbaren Referenzpaare, daher ungemessen.
- **Benchmark-System** (`tools/benchmark_suite.py`, Vorlage `examples/templates/benchmark_manifest.template.json`): je Paar Referenzkennfelder, Funde, Recall, exakte Layouts, richtige Achsen, Laufzeit, optional Spitzenspeicher; Präzision/False Positives/False Negatives **nur bei vollständiger Referenz**; Rolle `test`/`development`/`training` je Paar; nahezu identische Softwarestände (≥ 90 % gleiche Bytes) bilden eine Gruppe.
- **Neue vollständige Herstellerreferenzen** (BMW-XDFs-1, nur lokal): Bosch EDC17CP09 (TriCore, 2 MB inkl. Programm, EPK passt, 20 408/20 408 Objekte, 1645/1645 Achsen steigend), Siemens MSD85 und MSD80 (EPK passt), Bosch EDC16C35/C31 (Achsen 100 %). MSD80/MSD85 blieben als unabhängige Testdaten unangetastet.
- **Kopf-Datensätze** (nx, ny, X, Y, Z): Achsen auch vorzeichenbehaftet (EDC17-SWORD-Layouts), bis 1000 statt 200 je Datei, und die Achsen erkannter Datensätze werden als eigene 1D-Kandidaten gemeldet (neue Beweisklasse `axis:record`). Gegen Hersteller-A2L: EDC17CP09 exakt 46 → 157 (Präzision 62 → 71 %), **MSD85 (Test) 91 → 148 (72 → 74 %)**, **MSD80 (Test) 93–96 → 133–137 (73–74 → 77–78 %)**, EDC16C35 91 → 111, EDC16C31 93 → 123; ME9.2.1 56 → 109 (63 → 69 %). 1D exakt von 0–19 auf 212–354 bei 85–92 % Präzision. MS43/MS42/MS45 und Fehlalarme unverändert.
- A2L-Referenzen führen jetzt auch die Achsen innerhalb von Datensätzen als 1D-Objekte (wie XDF-Achsadressen); Benchmark und Kalibrierung akzeptieren eine explizite Basis (`REF@0x8000`) und prüfen sie gegen die Achsen.
- **Behoben:** Intel-HEX/S19 mit abschließendem DOS-Dateiende-Zeichen (`0x1A`) wurden abgewiesen (echte EDC16-Dateien).
- Import-Prüfung über alle Referenzpaare: decodierte Definitionsachsen steigen bei MS42, ME9, ME9.2.1, MS45, MED17, Subaru zu 99–100 %; Abweichungen ließen sich jeweils auf die XDF zurückführen (z. B. VAG-Achse als vorzeichenlos deklariert, Volvo-M4.4-XDF von anderer Motorvariante übernommen), nicht auf den Import.
- WinOLS-`.ols`: Versionsstruktur in 7 echten Projekten gefunden, der gelesene Inhalt stimmt aber nicht mit den Originaldateien überein (30–54 %) – kein Import, dokumentiert in `docs/ECU_SUPPORT.md`.
- **Installation und Updates für Anwender ohne Python:**
  - Paket: `dist/ECU-Studio-AI/ECU-Studio-AI.exe` (fester Name, damit Verknüpfungen Updates überleben) und `ECU-Studio-AI-<version>-windows-x64.zip` mit `.sha256`; Version aus `ecu_studio.__version__`.
  - `build_release.ps1`: zusätzlich `--self-check` der EXE, ZIP-Erstellung, Start des **entpackten ZIPs ohne Python im PATH**, optionaler Installer (Inno Setup 6, `packaging/installer.iss`: pro Benutzer ohne Adminrechte, Startmenü, Deinstallation).
  - `.github/workflows/release.yml`: Tag `vX.Y.Z` → Tag/Version- und CHANGELOG-Prüfung (`tools/release_notes.py`), Tests, Build, EXE-Tests, Installer, Build-Herkunftsbestätigung, GitHub-Release.
  - Update-Prüfung (`core/updates.py`, `ui/updates.py`): GitHub-Releases-API (`/releases/latest`, nur stabile Versionen), beim Start und höchstens täglich, abschaltbar (Einstellungen → „Automatisch nach Updates suchen“ / „Jetzt nach Updates suchen“), offline still; Dialog mit Version, Änderungen und „Jetzt aktualisieren“ / „Später erinnern“ / „Diese Version überspringen“.
  - Download nur von Release-URLs dieses Repositorys, SHA-256 gegen `.sha256` und GitHubs Asset-Digest, Größenprüfung, keine Umleitung auf fremde Server; Übergabe an den separaten Updater (`packaging/updater.ps1`) erst nach dem Schließen (ungespeicherte Arbeit wird abgefragt). Der Updater prüft jede Datei gegen `RUNTIME_INVENTORY.json` und eine vorhandene Authenticode-Signatur, übernimmt eigene Dateien, sichert die alte Version, führt `--self-check` aus und stellt bei Fehlern automatisch wieder her.
  - Gemessen: kompletter Build in frischer 3.13-Umgebung (396 Tests, EXE-Oberflächentest, entpacktes ZIP ohne Python), echtes Update des 50-MB-Pakets mit Selbsttest in 9 s inkl. Erhalt eigener Dateien; Updater-Fehlerfälle (falsche Prüfsumme, manipulierte Datei, fehlgeschlagener Selbsttest → Rollback) als Tests. Installer lokal nicht gebaut (Inno Setup nicht installiert); EXE nicht code-signiert.
- Offen: Code-Verweise für TriCore und PowerPC, 8051 mit Bankumschaltung (Volvo M4.4); Lernmodell nicht neu trainiert, weil die neuen Definitionen unvollständig sind (verrauschte Labels).

## 1.11.0 (17.10.2026)

- Smart Map Transfer mit bestätigten Definitionen, physikalischem Delta/Prozent, Konflikten, Zellvorschau, manueller Auswahl/Freigabe und atomarem Undo.
- CSV Log-to-Map mit Kanal-/Einheitenzuordnung, transparenten Soll/Ist-Regeln, bilinearer Belegungs-Heatmap, Editor-Zellnavigation und HTML-Bericht.
- Mehrere Kennfeldtabs, Schichten, Interpolation über physikalische Achsen, Glättung, disjunkte Auswahl, deklarative Rezepte und sichere Mehrprojekt-CLI.
- Virtueller Kennfeldkatalog, Favoriten/Gruppen, Dezimaleditor, Bitmasken-/Rohwertsuche, ZIP-BIN/ORI-Import und suchbarer Projektindex.
- Originalbackups, Recovery-Dateien, vorherige Projektstände, Hashintegrität, fsync/atomare Writes und Schutz der Originalpfade einschließlich Hardlinks.
- Veraltete Batch-Vorschauen gesperrt; Snapshot-Teilrestore verändert keine Stride-Lücken mehr; fehlender FORMATS-Import im Flächeneditor korrigiert.
- Vektorisierte Stride-Dekodierung und effizient angeordnete notwendige Scannerprüfungen. Vorher/Nachher auf gleichem synthetischen Korpus geprüft; reproduzierbare Größenbenchmarks.
- Schema-2-Migration mit Erhalt bestehender Datensätze; Provenienz-/Lineage-Gates für Training. MOD-Werte dürfen nicht unter ORI-Hash bestätigt werden. Modellkandidaten bleiben inaktiv.
- Strenge exakte Holdout-Metriken mit Herkunftsprüfung, real/synthetisch-Trennung, Leakage-Prüfung und optionalem Family-Holdout. Keine neuen realen Modellgewichte oder geprüften Multi-ECU-Labels erfunden.
- Windows-Regressionen, Qt-Integration, EXE-Build und Prüfung der paketierten Anwendung; siehe README_V1_11.md und QA_REPORT_V111.json.

## 1.10.0 (16.10.2026)
- Tatsächlich neues 24-Baum-ExtraTrees-Modell auf 4.000 synthetischen Oberflächen trainiert; portables JSON ohne Pickle, Inferenz mit NumPy.
- 1.000 Beispiele zur Validierung und 1.000 disjunkte synthetische Prozessbeispiele als Holdout. Alle Zahlen beziehen sich nur auf künstliche Strukturen.
- Modell als zusätzlicher Kandidaten-Hinweis im bisherigen Präzisions-Ranking integriert, niemals als bestätigter Kennfeldname, Achse oder Fahrzeugtyp.
- Kandidaten mit niedrigem Strukturwert leicht nachrangig behandelt, aber NICHT entfernt (keine validierte reale False-Negative-Rate).
- Bugfix: doppeltes Normalisieren bei der OOD/Unbekannt-Prüfung des semantischen ML-Modells entfernt.
- Zusätzlich zu einem Einzel-Firmware-Holdout erfolgt bei verifizierten Familienmodellen jetzt eine Leave-One-Firmware-Out-Prüfung. Mindestwerte sind Freigabebedingung.
- Kein neues semantisches ML-Modell freigegeben: unverändert 0 unabhängig geprüfte Trainingslabels für neue ECU-/TCU-Familien.
- Keine Drittanbieter-BINs eingebunden oder verteilt. Windows-GUI weiterhin nicht auf echter Windows-Maschine getestet.

---

# v1.8 – 2026-10-16

- Klickbare Kennfeld-Heatmap und neue 2D-Kurvenschnitte (Zeile/Spalte, originale vs. bearbeitete Werte) mit Sprung in editierbare Einzelzellen.
- Verbesserte 3D-Oberfläche mit ORI/MOD-Drahtgitter-Vergleich, Dreh-/Neigungs- und Zoomsteuerung.
- Hashgebundener Import geprüfter, expliziter Prüfbereichs-Profile; lesende CRC32/Summationsprüfung für definierte Bereiche. `unknown` bei fehlendem Profil, `mismatch` bei Differenz; **keine ECU-universelle Checksum-Garantie und keine Reparatur**.
- Integrierter Kalibrierungs-Audit bei BIN-Export: Deltaübersicht, Zelländerungen, ungeprüfte Kennfelder, Dateihash und Bytes außerhalb von Tabellen. JSON-Bericht und CLI.
- Automatische Kennfeldgruppen mit nachvollziehbaren Kriterien, nie automatisches Hochstufen struktureller Kandidaten zu bestätigten ECU-Funktionen; interaktiver Baum und CSV-Export.
- Synthetischer Checksum-Test und sechs neue Regressionstests. **160 bestanden, 4 übersprungen**; Qt-GUI/Windows-EXE mangels PySide6 und Windows in dieser Umgebung nicht live getestet.

---

# v1.7 – 2026-10-16

- GUI-Blocker behoben: `require_image()` liefert wieder booleschen Erfolgswert.
- Read-only ORI/MOD-Kennfeld- und Zellvergleich (strided und endian-korrekt), Einzelzell-/Summen-CSV, Diff-Dialog mit Sprungfunktion.
- Neue Hash-genaue Fahrzeug-/ECU-Identitätsdatenbank mit atomarem, belegpflichtigem JSON-Massenimport und Konfliktsperre; zusätzliche vorsichtige Bosch-Text-Familienhinweise.
- Präzisionssuche ergänzt um konservative Nachbarachsen-Hinweise (ohne automatische Kennfeld-/Einheitenfreigabe).
- Transparentes Datenbank-Abdeckungsfenster für Audi / Mercedes-Benz / BMW / Opel / Lamborghini und read-only CLI-Workflows.
- Neues synthetisches ORI/MOD-Beispiel und neue Regressionstests. Keine neuen echten Hersteller-Firmware-Trainingspaare.

---

# v1.6 – 2026-10-16

- Präzisions-Postfilter für 2D-Struktur, Endian-Ambiguität und überlappende Kandidaten; unbekannte Funktion immer unbekannt.
- Strengere MS43-Strukturmodell-Abstention bei generischen linearen Ebenen/Rauschflächen.
- Familiengebundene supervisierte Prognose, OOD-Gate und Oberflächen-Duplikatsperre über Firmware-Holdouts.
- Markenübergreifende Referenzverwaltung (7 Links/Hinweise für Audi, BMW, Opel, Mercedes und Lamborghini), vier konkrete per Git-Blob gepinnte XDF-Pfade; keine Drittanbieter-BINs enthalten.
- Windows-GUI-Quellenanzeige, Offline-SQLite-Index, CLI und synthetischer Reproduktionsbenchmark.
- 146 Tests bestanden, drei übersprungen. Windows-Laufzeit nicht ausgeführt.
- **Kein weiteres supervised Training erfolgt:** unabhängig verifizierte Kennfeldlabels weiterhin 0, MS43-Modell aus v1.5 unverändert.

---

# v1.5 – 2026-10-16

- Reales PCA/SVD-Strukturmodell aus 67 MS43-Rohwertoberflächen trainiert und als JSON in Paket integriert. Externe Ausgangsdefinitionen unbestätigt; **keine** automatischen Funktionsnamen als sicher behauptet.
- Aktive Prüfqueue und Erklärungssuche für unsichere, unbekannte Tabellen.
- Familienregister für MD1/MG1/EDC17/EDC16/EDC15/ME-MED/SIMOS/SID/DCM/Denso/GS20/ZF.
- Explizite XDF/A2L-Datenaufnahme mit Firmware-SHA, manuell geprüfter Identität und bei A2L obligatorischen Speichersegmenten.
- Familienbezogenes supervised Training mit Klasse-/Firmware-Holdout und Mindestpräzision/-trefferquote; verweigert derzeit Freigabe wegen 0 unabhängiger Labels.
- Training/Status/Prüfqueue zusätzlich in der GUI; Schutz vor alten, ungeprüft familienübergreifenden ML-Klassifizierungen.
- 143 Python-Tests bestanden. Windows-Qt nicht live validiert.

---

# Version 1.4 – Öffentliche Datenbank befüllt

- 14 konkrete und SHA-gepinnte XDF-Quellen (MS41, MS42, MS43, GS20).
- 118 echte, lizenz- und quellengebundene Kennfeld-Metadatensätze aus MS41/MS42/MS43.
- Separate SQLite mit 81 auf die echte MS43-BIN-SHA bezogenen, **nicht** fachlich bestätigten XDF-Vorschaudefinitionen; BIN selbst nicht mitgeliefert.
- Erststart-Seed aller vorhandenen SQLite-Kataloge idempotent und ohne Überschreiben bestehender Daten.
- Windows-Menü: öffentlicher Quellenkatalog, SHA-gepinnter XDF-Download und manuelle MS43-Offline-Vorschau.
- CLI: öffentliche Quellen auflisten, softwaregebundenen Original-XDF-Import auslösen, separate Offline-Vorschau indexieren.
- Lizenzhinweise und Originalquellen dokumentiert; keine fremden Daten als validierte Trainingsbeispiele markiert.
- 137 Tests bestanden, GUI nicht live auf Windows getestet.

---

# v1.3 – Erkennungsarchitektur in drei Ebenen

- Neu: opt-in SQLite-Definitionsdatenbank mit ECU-/Quellenhash, Familienzuordnung und rückverfolgbarer Herkunft.
- Neu: erneut geladene byteidentische Definitionen, nach Nutzerfreigabe.
- Neu: manuelle Fachprüfung pro Map, erforderlich für Referenztransfer und ML-Training.
- Neu: Batchimport für hunderte bis tausende lokale BIN/XDF-Paare aus JSON-Paarlisten.
- Neu: Referenzbasierte Suche für verschobene und moderat veränderte, zusammenhängende Map-Matrizen derselben ECU-Familie.
- Neu: Einzigartigkeitsprüfung mit zweitbestem Treffer und Mehrdeutigkeitsabstinenz.
- Neu: rein lokal trainierbares, versioniertes JSON-ML-Modell mit Firmware-getrenntem Holdout und klassenspezifischem Recall.
- Neu: NumPy-ML-Features aus Oberflächen, Gradienten und Statistiken; Score- und Qualitätsabstinenz.
- Neu: Qt-Menüaktionen und Hintergrundworker für Matching sowie Batchimport.
- Neu: CLI `python -m ecu_studio.tools.recognition_v13` für Index, Batch, Training und Erkennungsberichte.
- Schutz: Nach Veränderung einer bereits bestätigten Definition fällt der Bestätigungsstatus zurück.
- Tests: 132 bestanden, einschließlich echtem Upload-Dateiprofil, verschobenem Map-Fund, doppeltem/mehrdeutigem Fund und ML-Firmware-Holdout mit synthetischen Daten.

Nicht geändert: XDF/A2L-Parser enthalten weiterhin einen dokumentierten Teilumfang; keine 100-%-Semantik unbekannter Firmware. Keine neuen Checksummen-/Flash-Funktionen.

## 1.9.0 (16.10.2026)
- Neuer opt-in 1D-TCU-(X,Y)-Kurvenscanner; Strides, BE/LE, Terminator, keine Typfreigabe.
- Firmware-Holdout-Benchmark mit SHA-256, Split-Leakage-Prüfung, ein-zu-eins zugeordneten Kennfeldpositionen und transparenter räumlicher Deckungsmetrik.
- Quellenkatalog für Subaru 5EAT (Hitachi/Denso), Volvo ME7, Hyundai SIM2K, VAG DQ250.
- Realdaten-Vorfilterdiagnose an drei publizierten Holden-68HC11-Bankfragmenten, keine Labels und keine ROM-Weitergabe.
- Weitere registrierte ECU/TCU-Familien, ausdrücklich ohne neue automatische Typidentifikation.
- Neues Windows-Werkzeugmenü für 1D-Getriebekurven.
- Keine neuen KI-Funktionslabels oder semantischen Trainingsgewichte: es fehlen geprüfte, rechtmäßig verwendbare Trainings-/Holdout-Paare.
