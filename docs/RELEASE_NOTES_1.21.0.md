# ECU Studio AI 1.21.0 – Release Notes

**Stabile Version vom 03.12.2026. Stable release of 3 Dec 2026.**

Fasst die Vorabversionen [1.21.0-rc1](RELEASE_NOTES_1.21.0-rc1.md) und [1.21.0-rc2](RELEASE_NOTES_1.21.0-rc2.md)
sowie die Stabilitätskorrekturen danach zusammen. Freigabekriterien und Entscheidungen:
[Weg zu 1.21.0 stabil](STABLE_1.21.0.md). Gemessener Stand je Steuergerätefamilie:
[Support-Matrix](ECU_SUPPORT_MATRIX.md). Gesamtstand: [Roadmap](../ROADMAP.md).

---

## Deutsch

Erste stabile Version der Linie 1.21. Gegenüber 1.20.1 erkennt sie Kennfelder ohne Definition auf mehr Wegen, vor
allem in TriCore-Programmen und in Datensätzen mit Kopf. Sie nennt offene Datentypfragen mit „?“ und prüft jede
Bearbeitung zentral, bevor Bytes geschrieben werden. Sie startet auch mit beschädigten lokalen Daten und hat
geprüfte Update-, Abbruch- und Wiederherstellungswege. Alle automatisch erkannten Kennfelder, Achsen und Datentypen
bleiben **ungeprüfte Vorschläge**, bis du sie selbst geprüft hast.

Gütezahlen nennen diese Notes bewusst nicht. Die Messungen stammen aus privaten Referenzdaten eines Datengebers und
sind **nicht unabhängig bestätigt**. Mit Datenrolle und Datum stehen sie in der Support-Matrix.

### Auf einen Blick

- **Mehr Kennfelder ohne Definition:** verlagerte TriCore-Kalibrierbereiche, Zeigertripel, Achssuch-Routinen,
  Datensätze mit gemischten Achsbreiten, Kennlinien aus Interpolationsroutinen.
- **Unsicherheit sichtbar:** Wertebreite, Vorzeichen und Byte-Reihenfolge haben je einen Status mit Beleg, offene
  Fälle tragen „?“.
- **Zentrale Schreibprüfung:** Jede Änderung an Bytes wird unmittelbar vor dem Schreiben gegen alle betroffenen
  Kennfelder und gespeicherten Achsen geprüft, mit deren tatsächlicher Zellbreite.
- **Robuster Start:** Beschädigte lokale Daten führen zu einem gekennzeichneten eingeschränkten Modus statt zu einem
  Abbruch; die betroffene Datei wird nie verändert.
- **Sichere Updates:** Ein Update kann nach Download und Prüfung abgelehnt werden; die vorherige Version bleibt als
  Sicherung und lässt sich wiederherstellen.
- **Unterstützte Steuergeräte:** neue Übersicht mit Status je Funktion und den Messungen dahinter, auf Deutsch und
  Englisch.
- **Experimentelles bleibt getrennt:** Funktionshypothesen sind ab Werk aus. Funde aus den neuen TriCore-Codebelegen
  sind einzeln als experimentell gekennzeichnet.

### Kennfelderkennung ohne Definition

- **TriCore-Programmcode:** Tabellen, die das Programm an Interpolationsroutinen übergibt, auch bei verlagertem
  Kalibrierbereich. Tabellen aus Zeigertripeln (Daten, X-Achse, Y-Achse) und Achssuch-Routinen mit unbelegten
  Achsen kommen hinzu. Adressen, die der Code direkt lädt, beginnen ein eigenes Objekt und widerlegen
  widersprechende Datenmuster.
- **Kennlinien und Achsen aus dem Code:** Interpolieren Routinen Kennlinien aus ihrem eigenen Datensatz, ergibt jeder
  Aufruf eine Kennlinie. Ein Kopf, den eine Routine an vielen Aufrufen mit derselben Breite als Achse liest, gilt
  auch mit gleichen Stützstellen als Achse.
- **Datensätze mit Kopf (Anzahl + Achsen):** Erkannt werden gemischte Achsbreiten (8/16 Bit) und
  vorzeichenbehaftete Bytes. Die Wertebreite kommt aus der Grenze zum nächsten Datensatz. Eine Byte-Reihenfolge je
  Abbild wird nur festgelegt, wenn eine klare Mehrheit der Datensätze sie bestimmt.
- **Weniger Fehlfunde:** Glätte-Lesarten, denen ein Datensatzkopf oder ein adressiertes Einzelobjekt widerspricht,
  werden verworfen. Ein Fund mit Codebeleg wird nicht von einem reinen Datenmuster verdrängt.
- **Namensübertragung zwischen Softwareständen:** Flache Blöcke werden nur mit zwei übereinstimmenden Ankern
  übertragen. Übertragene Namen sind als „Name übertragen (ungeprüft)“ markiert. ECU-Adresse und nicht bestätigte
  Achsobjekte des Schwesterstands werden nicht übernommen.
- **Experimentell gekennzeichnet:** Beruht ein Fund auf den in dieser Linie neuen TriCore-Codebelegen
  (Kennlinienroutinen, nur im Code erkennbare Achsen, die beiden Achssuchen einer Routine), beginnen Beleg und Notiz
  mit „Experimentell (TriCore-Programmcode)“. Die Codebelege sind nur an zwei TriCore-Linien eines Datengebers
  gemessen.

### Datentyp, Achsen und Prüfhilfen

- **Datentyp mit Status und Quelle:** Wertebreite, Vorzeichen und Byte-Reihenfolge sind „bestätigt“, „abgeleitet“,
  „alternativ“ oder „unbestimmt“, jeweils mit Beleg. Offene Fälle tragen „?“ statt einer stillen Wahl. Die
  Detailansicht zeigt dieselben Bytes in jeder offenen Lesart als Rohwerte.
- **Achsenreferenzen und Achsidentität:** Jede Achse ist „gespeichert“, „fest“ oder „ungeklärt“. Gemeinsame Achsen
  sind „eindeutig gemeinsam“, „plausibel gemeinsam“, „wertgleich“ oder „unbekannt“. Gleiche Werte allein verbinden
  nie zwei Achsen.
- **Filter und Prüfliste:** Filter für unbelegte Datentypen, Überschneidungen, gemeinsame und ungeklärte Achsen;
  Prüfgründe mit fehlendem Beleg. Die Reihenfolge der Prüfliste zählt Gründe, sie ist keine Wahrscheinlichkeit.
- **Funktionshypothesen (experimentell, ab Werk aus):** Funktionsvermutungen je Tabelle und die zugehörigen Filter
  erscheinen nur nach *Werkzeuge → Funktionshypothesen anzeigen (experimentell)*; die Wahl bleibt gespeichert.
  Grund: Bei Funktionen, die in der Definition fehlen, entstehen nur falsche Namen. Der Funktionsgraph öffnet nur
  auf Aufruf und trägt „experimentell“ im Titel.

### Sichere Bearbeitung

- **Zentrale Schreibprüfung:** Jede Änderung an Bytes wird unmittelbar vor dem Schreiben geprüft: Zelle,
  Hexansicht, Fläche, Stapel, Rezept, Übertragung, Wiederherstellung und Checksummenkorrektur. Betrifft sie andere
  Kennfelder oder eine gespeicherte Achse, werden alle Betroffenen gezeigt und müssen bestätigt werden.
- **Abgelehnt statt bestätigt:** Schreiben in eine gemeinsame Achse mit unbekannter Identität wird abgelehnt, bis sie
  technisch geklärt ist. Die Klärung verfällt, wenn sich Firmware, Layout, Nutzer oder Zellbreite ändern.
- **Zellbreite gespeicherter Achsen:** Geschützt wird der tatsächliche Speicherbereich (8, 16 oder 32 Bit,
  Float32). Bei unbekannter Breite wird vorsichtig mit 4 Byte je Stützstelle geschützt.
- **Widersprüchliche Rezepte** werden vor dem Schreiben abgelehnt. Vorschläge gelten nie als geprüfte Grundlage für
  Änderungen oder eine Flashfreigabe.
- **Versionsvergleich:** Geänderte Definitionen werden mit den betroffenen Feldern gemeldet. Geänderte Füllbytes
  zwischen den Zellen gepaddeter Kennfelder zählen nicht als Kennfeldänderung.
- **Prüfstatus im Definitionseditor:** Auch eine geänderte Einheit setzt ihn zurück; eine erneute Bestätigung gilt
  nur für den Stand, für den sie gegeben wurde.
- **Smart Transfer:** Unterschiedliche oder vertauschte Achsrollen blockieren auch die direkte Übertragung.

### Stabilität und Datensicherheit

- **Start trotz beschädigter Daten:** Lässt sich die Definitionsdatenbank, die Fingerprint-Bibliothek oder das
  Projektverzeichnis nicht öffnen, startet das Programm im gekennzeichneten eingeschränkten Modus. Die Datei wird nie
  gelöscht, repariert oder überschrieben; der Grund steht im lokalen Startprotokoll.
- **Projekte öffnen:** Alle Abschnitte werden geprüft, bevor der Arbeitsbereich ersetzt wird. Ein fehlerhaftes
  Projekt lässt den aktuellen Stand unverändert. Fehlt die Originaldatei oder stimmt sie nicht mehr, bietet das
  Programm die per SHA-256 geprüfte Sicherung des Projekts an, auch wenn dort jetzt eine Datei über 128 MiB liegt.
- **Automatische Wiederherstellungsprojekte** liegen nur noch im Benutzerordner `.ecu_studio_ai\recovery`, je
  Fenster eine eigene Datei. Sie überschreiben nie ein gespeichertes Projekt oder die Datei eines anderen Fensters.
- **Fingerprint-Bibliothek:** Zwei Fenster, die nacheinander speichern, verlieren keine Einträge mehr; eine
  unlesbare Bibliothek wird nie überschrieben.
- **Analyse:** hängt nicht mehr, wenn ein Arbeitsschritt selbst mit einer Zeitüberschreitung endet; die Zahl der
  Worker ist auf die Grenze von Windows beschränkt.
- **Einstellungen und Tests:** Der Selbsttest nach einem Update arbeitet nur mit Wegwerf-Ordnern und liest oder
  schreibt weder Benutzerdatenbanken noch die Registry.

### Unterstützte Steuergeräte

- **Hilfe → Unterstützte Steuergeräte …** zeigt 36 Einträge mit Status je Funktion (13 Funktionen, acht
  Statuswerte von „unabhängig validiert“ bis „nicht unterstützt“). Jede Messung trägt Programmversion, Datum,
  Datenrolle und Abbildart.
- Neu gemessen mit 1.21.0-rc2: Bosch MEVD17.2, MEVD17.2.3, ME9 (N40), Siemens MSD80, MSV90; wiederholt: MS42, MS43,
  MSD80-Vollflash. **Keiner dieser Einträge ist unabhängig validiert.** Ältere Messungen sind als historisch
  gekennzeichnet.
- Fehlende Werte stehen als „–“, nie als 0. Die Übersicht erscheint vollständig auf Deutsch und Englisch. Keine
  Angabe ist eine Flashfreigabe.

### Lokaler Erkennungstest für Tester

- **Werkzeuge → Kennfelderkennung überprüfen (lokaler Test) …** führt durch eine Messung mit eigener Firmware und
  passender Definition (A2L, XDF oder CSV), mit Abbruch und vollständiger Vorschau vor dem Export.
- Exportiert werden nur gerundete Zählwerte, erst nach ausdrücklicher Wahl eines Dateinamens; vorhandene Dateien
  werden nie überschrieben. Das Programm sendet nichts. Anleitung: [deutsch](BETA_TESTER_ANLEITUNG.md),
  [englisch](BETA_TESTER_GUIDE.md).

### Updates und Installation

- **Von 1.20.1:** *Einstellungen → Jetzt nach Updates suchen* bietet 1.21.0 an. Das Update fragt vorher, wird per
  SHA-256 geprüft und lässt die vorherige Version als Sicherung zurück. Alternativ Installer oder ZIP aus diesem
  Release. Projekte und Einstellungen bleiben erhalten.
- **Von 1.21.0-rc1 oder -rc2:** Der stabile Kanal bietet 1.21.0 an, der Testkanal ebenfalls.
- **Ablehnen und zurück:** Wer „Update bereit“ mit *Nein* beantwortet, arbeitet unverändert weiter; es startet
  nichts. *Einstellungen → Vorherige Version wiederherstellen …* stellt die gesicherte Version wieder her. Wird das
  Schließen abgelehnt, verfällt ein bestätigtes Update oder eine Wiederherstellung.
- **Automatische Update-Suche** ist ab Werk aus (offline zuerst). Der stabile Kanal bietet nie eine Vorabversion an.
- **Prüfen:** Zu jedem Paket gehört eine `.sha256`-Datei; die Build-Herkunft lässt sich mit
  `gh attestation verify <Datei> --repo PCTestAdmin/ECU-Studio-AI` prüfen. Die Dateien sind **nicht signiert**
  (weder Authenticode noch Update-Signatur); Windows kann beim ersten Start warnen.

### Bekannte Einschränkungen

- **Automatisch erkannte Kennfelder, Achsen und Datentypen sind ungeprüfte Vorschläge.** Auch ein Datentyp ohne „?“
  ist nur ein Vorschlag. Keine Zusage zur Erkennungsgenauigkeit, keine Zertifizierung für bestimmte Firmware oder
  Steuergeräte.
- **Keine unabhängige Validierung:** Alle Erkennungsverbesserungen dieser Linie sind nur an den Referenzdaten eines
  Datengebers gemessen. Nach der ersten Holdout-Messung wurden diese Daten nur noch als Regressionstest verwendet.
- **TriCore-Codebelege, Kennlinien aus dem Code, Funktionshypothesen und Funktionsgraph sind experimentell.**
- **MEVD17.2:** Gemeinsame Achsen werden kaum gefunden; viele bleiben „unbekannt“ und sind dann nicht beschreibbar,
  bis sie technisch geklärt sind. **MEVD17.2.3:** Auf Vollflashs bleiben Fehlzuordnungen. **MSV90:**
  Byte-Reihenfolge und Vorzeichen sind nicht immer sicher bestimmt; sie tragen dann „?“.
- **Achsen ohne Typangabe** (z. B. aus älteren Projekten) werden mit 4 Byte je Stützstelle geschützt. Das kann
  zusätzliche Rückfragen auslösen; Abhilfe: Definition neu importieren oder den Zelltyp im Definitionsdialog angeben.
- **Checksummen nur teilweise unterstützt**, **keine allgemein vertrauenswürdige OEM-Signaturvalidierung** und
  **keine automatische Flashfreigabe**.
- Kein Modelltraining mit den privaten Firmwaredaten des Datengebers. Das Programm sendet keine Daten.

---

## English

The first stable release of the 1.21 line. Compared with 1.20.1 it detects maps without a definition in more ways,
mainly in TriCore programs and in records with a header. It shows open data type questions with "?" and checks every
edit centrally before bytes are written. It also starts with damaged local data, and its update, cancel and restore
paths have been tested. All automatically detected maps, axes and data types remain **unreviewed proposals** until
you have checked them yourself.

These notes deliberately give no quality figures. The measurements come from one data provider's private reference
data and are **not independently confirmed**. They are listed with data role and date in the support matrix.

### At a glance

- **More maps without a definition:** relocated TriCore calibration areas, pointer triples, axis search routines,
  records with mixed axis widths, curves from interpolation routines.
- **Uncertainty made visible:** value width, sign and byte order each carry a status with evidence; open cases are
  marked "?".
- **Central write check:** every byte change is checked immediately before writing against all affected maps and
  stored axes, using their actual cell width.
- **Robust start:** damaged local data leads to a marked restricted mode instead of a crash; the affected file is
  never changed.
- **Safe updates:** an update can be declined after download and check; the previous version is kept as a backup
  and can be restored.
- **Supported ECUs:** new overview with a status per function and the measurements behind it, in German and English.
- **Experimental features stay separate:** function hypotheses are off by default. Finds from the new TriCore code
  evidence are marked experimental one by one.

### Map detection without a definition

- **TriCore program code:** tables that the program passes to interpolation routines, also with a relocated
  calibration area. Tables from pointer triples (data, X axis, Y axis) and axis search routines with unused axes are
  added. Addresses that the code loads directly start an object of their own and refute contradicting data patterns.
- **Curves and axes from the code:** routines that interpolate curves from their own record yield one curve per
  call. A header that a routine reads as an axis with the same width at many calls counts as an axis even with equal
  breakpoints.
- **Records with a header (count + axes):** mixed axis widths (8/16 bit) and signed bytes are detected. The value
  width comes from the boundary to the next record. One byte order per image is set only when a clear majority of the
  records determines it.
- **Fewer false finds:** smoothness readings contradicted by a record header or an addressed single object are
  discarded. A find with code evidence is not displaced by a pure data pattern.
- **Name transfer between software versions:** flat blocks are transferred only with two matching anchors.
  Transferred names are marked "name transferred (unchecked)". The ECU address and unconfirmed axis objects of the
  sibling version are not taken over.
- **Marked experimental:** when a find rests on the TriCore code evidence new in this line (curve routines, axes
  recognisable only in code, the two axis searches of one routine), its evidence and note start with "Experimental
  (TriCore program code)". The code evidence has only been measured on two TriCore lines of one data provider.

### Data type, axes and review aids

- **Data type with status and source:** value width, sign and byte order are "confirmed", "derived", "alternative"
  or "undetermined", each with evidence. Open cases carry "?" instead of a silent choice. The detail view shows the
  same bytes in every open reading as raw values.
- **Axis references and axis identity:** every axis is "stored", "fixed" or "unresolved". Shared axes are "clearly
  shared", "plausibly shared", "equal values" or "unknown". Equal values alone never link two axes.
- **Filters and review list:** filters for unproven data types, overlaps, shared and unresolved axes; review reasons
  with the missing evidence. The order of the review list counts reasons; it is not a probability.
- **Function hypotheses (experimental, off by default):** function guesses per table and their filters appear only
  after *Tools → Show function hypotheses (experimental)*; the choice is kept. Reason: for functions missing from
  the definition only wrong names result. The function graph opens only on request and has "experimental" in its
  title.

### Safe editing

- **Central write check:** every byte change is checked immediately before writing: cell, hex view, area, batch,
  recipe, transfer, restore and checksum correction. If it affects other maps or a stored axis, all affected ones
  are shown and must be confirmed.
- **Rejected instead of confirmed:** writing into a shared axis with unknown identity is rejected until it has been
  resolved technically. The resolution expires when firmware, layout, users or cell width change.
- **Cell width of stored axes:** the actual memory range is protected (8, 16 or 32 bit, Float32). With an unknown
  width, 4 bytes per breakpoint are protected as a precaution.
- **Contradicting recipes** are rejected before writing. Proposals never count as a reviewed basis for changes or a
  flash release.
- **Version comparison:** changed definitions are reported with the affected fields. Changed padding bytes between
  the cells of padded maps no longer count as a map change.
- **Review status in the definition editor:** a changed unit now resets it as well; a renewed confirmation only
  applies to the state it was given for.
- **Smart Transfer:** different or swapped axis roles now also block a direct transfer.

### Stability and data safety

- **Start despite damaged data:** if the definition database, the fingerprint library or the project folder cannot
  be opened, the program starts in a marked restricted mode. The file is never deleted, repaired or overwritten; the
  reason is in the local start log.
- **Opening projects:** all sections are checked before the workspace is replaced. A faulty project leaves the
  current state unchanged. If the original file is missing or no longer matches, the program offers the project's
  backup, verified by SHA-256, also when a file larger than 128 MiB now sits at its path.
- **Automatic recovery projects** are kept only in the user folder `.ecu_studio_ai\recovery`, one file per window.
  They never overwrite a saved project or another window's file.
- **Fingerprint library:** two windows saving one after the other no longer lose entries; an unreadable library is
  never overwritten.
- **Analysis:** no longer hangs when a work step itself ends with a timeout; the number of workers is limited to the
  Windows limit.
- **Settings and tests:** the self-test after an update only uses throwaway folders and neither reads nor writes user
  databases or the registry.

### Supported ECUs

- **Help → Supported ECUs …** shows 36 entries with a status per function (13 functions, eight status values from
  "independently validated" to "not supported"). Every measurement carries program version, date, data role and
  image type.
- Newly measured with 1.21.0-rc2: Bosch MEVD17.2, MEVD17.2.3, ME9 (N40), Siemens MSD80, MSV90; repeated: MS42,
  MS43, MSD80 full flash. **None of these entries is independently validated.** Older measurements are marked
  historical.
- Missing values are shown as "–", never as 0. The overview is fully available in German and English. No entry is a
  release for flashing.

### Local detection test for testers

- **Tools → Check map detection (local test) …** guides through a measurement with your own firmware and a matching
  definition (A2L, XDF or CSV), with cancel and a complete preview before export.
- Only rounded counts are exported, and only after you explicitly choose a file name; existing files are never
  overwritten. The program sends nothing. Guide: [German](BETA_TESTER_ANLEITUNG.md),
  [English](BETA_TESTER_GUIDE.md).

### Updates and installation

- **From 1.20.1:** *Settings → Check for updates now* offers 1.21.0. The update asks first, is verified by SHA-256
  and keeps the previous version as a backup. Alternatively use the installer or ZIP from this release. Projects and
  settings are kept.
- **From 1.21.0-rc1 or -rc2:** the stable channel offers 1.21.0, and so does the test channel.
- **Decline and go back:** answering "Update ready" with *No* leaves the program running unchanged; nothing starts.
  *Settings → Restore previous version …* restores the backed-up version. If closing is refused, a confirmed update
  or restore expires.
- **Automatic update check** is off by default (offline first). The stable channel never offers a pre-release.
- **Verify:** every package has a `.sha256` file; build provenance can be checked with
  `gh attestation verify <file> --repo PCTestAdmin/ECU-Studio-AI`. The files are **not signed** (neither Authenticode
  nor update signature); Windows may warn on first start.

### Known limitations

- **Automatically detected maps, axes and data types are unreviewed proposals.** A data type without "?" is also only
  a proposal. No promise of detection accuracy, no certification for specific firmware or ECUs.
- **No independent validation:** all detection improvements of this line have only been measured on one data
  provider's reference data. After the first holdout measurement this data was only used as a regression test.
- **TriCore code evidence, curves from code, function hypotheses and the function graph are experimental.**
- **MEVD17.2:** shared axes are rarely found; many stay "unknown" and cannot be written until they have been resolved
  technically. **MEVD17.2.3:** misassignments remain on full flashes. **MSV90:** byte order and sign are not always
  determined reliably; they are then marked "?".
- **Axes without a type** (e.g. from older projects) are protected with 4 bytes per breakpoint. This can cause
  additional confirmations; remedy: re-import the definition or set the cell type in the definition dialog.
- **Checksums only partially supported**, **no generally trustworthy OEM signature validation** and **no automatic
  flash release**.
- No model training with the data provider's private firmware data. The program sends no data.
