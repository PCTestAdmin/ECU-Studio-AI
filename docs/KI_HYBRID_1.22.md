# ECU Studio AI Hybrid Engine – Arbeitspakete A, B, C (1.22.0, in Entwicklung)

Stand: 29.11.2026, Zweig `feat/1.22-nextgen`. Nichts hiervon ist veröffentlicht, kein ausgeliefertes Modell wurde
ersetzt. Vorgänger: [KI_ANALYSE_1.22.md](KI_ANALYSE_1.22.md) (Pipeline, F1 auf 7 Testtabellen).
Fortsetzung: [KI_PAKET_D_1.22.md](KI_PAKET_D_1.22.md) (v110 entfernt, MapNet-Lesart-Suche, vollständige Benchmarks).

## A – Trainingsdatenbestand

### A.1 Quellenprüfung (Herkunft, Lizenz, erlaubte Nutzung)

| Quelle | Lizenz | Training | Gewichte ausliefern | Rolle | Begründung |
|---|---|---|---|---|---|
| rusEFI `14aceec4` (Motorvorgaben `.cpp/.h`, Abstimmungen `.msq`) | GPL-3.0 + rusEFI-Zusatzbedingungen | ja | ja, mit Namensnennung | Training/Validierung/Test (gruppiert) | gleiche Lizenz wie ECU Studio AI; Lizenztext = `training/RUSEFI_LICENSE.txt` (SHA-256 identisch) |
| FOME `1244fd66` | GPL-3.0 + gleiche Zusatzbedingungen (Text identisch) | ja | ja, mit Namensnennung | wie oben | Abspaltung von rusEFI |
| rusEFI `cf2988a6` (Korpus 1.13, Trainingsdaten von v113) | GPL-3.0 | ja | ja | nur Regression | Teilmenge des neuen Korpus; markiert, welche Tabellen v113 gesehen hat |
| Synthetischer Generator (`tools/synth_maps.py`) | eigen (GPL-3.0) | ja | ja | nur Ergänzung | nie unabhängiger Test |
| Speeduino-Abstimmungen (`speeduino/Tunes`) | CC BY-NC 4.0 | **nein** | **nein** | – | Nicht-kommerziell-Klausel unvereinbar mit GPL-Auslieferung |
| Speeduino-Firmware | GPL-2.0 (Lizenztext Version 2) | **nein** | – | – | enthält keine Abstimmungswerte (nur `.ini`-Definition); GPL-2.0-only/GPL-3.0 ungeklärt |
| FreeEMS (`freeems-vanilla`) | keine angegeben | **nein** | – | – | ohne Lizenz kein Nutzungsrecht |
| Community-XDF-Sammlungen | keine angegeben | **nein** | – | – | ohne Lizenz; Definitionen fremder OEM-Firmware |
| rusEFI-Online-Abstimmungen | je Upload nicht angegeben | **nein** | – | – | Nutzeruploads ohne Lizenzangabe |
| Private OEM-Firmware und A2L (MEVD17.2, MSD80, MSV90, ME9) | privat | **nein** (auch keine Merkmale) | – | Entwicklung: nur Auswertung; Holdout: nur Regression | keine ausdrückliche Trainingsberechtigung |

Versionierter Katalog: [`ml/data_catalog.json`](../ml/data_catalog.json), geprüft mit
`python -m ecu_studio.tools.data_catalog ml/data_catalog.json` (Prüfsummen, Zählung der Basistabellen aus der Datei,
Ablehnung privater oder nicht freigegebener Daten in Trainingsrollen; Test `tests/test_ai_data_1_22.py`).

### A.2 Offener Korpus `ml/data/open_corpus_v1.json`

`python -m ecu_studio.tools.open_corpus CHECKOUT=rusefi/rusefi CHECKOUT=FOME-Tech/fome-fw --out …` liest nur
unveränderte Checkouts (geänderter Checkout oder ungeprüfte Quelle: Abbruch), parst Text (nichts wird ausgeführt) und
speichert je **unabhängiger Basistabelle** einen Vertreter mit allen Fundstellen (Repository, Pfad, Git-Blob,
Werte-Hash). Kodierungen, Einheiten, Kopien und **größenveränderte** Fassungen derselben Tabelle (Fingerabdruck
unabhängig von der Größe) sind eine Basistabelle.

| | Fundstellen | Basistabellen |
|---|---:|---:|
| Kennfelder (2D) | 191 | **40** |
| Kennlinien | 299 | 34 |
| Achsen | 1.321 | 35 |
| gesamt | 1.811 | 109 |

Kennfelder je Familie (Leckage-Einheit): Hyundai 7, Mazda 8, Honda 1, Ford 1, rusEFI-Testabstimmungen 10,
**gemeinsame Vorgaben 13** (dieselbe Tabelle in mehreren Motorfamilien – gehört keiner Familie, sonst wäre sie
Training und Test zugleich). Nach dem Filter der Pipeline (mindestens 3 × 3 und 8 verschiedene Werte) bleiben
**31** Kennfelder (14 davon hat der Ranker v113 im Training oder in der Validierung gesehen).

**Blocker (dokumentiert):** Mehr rechtmäßig nutzbare, unabhängige Kennfelder gibt es in den geprüften offenen
Quellen nicht. Der Zuwachs gegenüber 1.21 ist vor allem methodisch: statt 7 fester Testtabellen wird **jede**
Tabelle genau einmal getestet (Leave-one-family-out), von Modellen, die ihre Familie nie gesehen haben. Für einen
belastbaren Sprung bei OEM-Steuergeräten fehlen Paare mit Trainingsfreigabe; die privaten Referenzen dürfen ohne
ausdrückliche Berechtigung nicht verwendet werden.

## B – Synthetischer Generator und schwere Negative (`tools/synth_maps.py`)

- **Flächen:** Rampe, Sättigung, Grat (zündungsähnlich), Hügel (Füllungsgrad), Plateau (Begrenzung), Stufen
  (stückweise linear), Lambda-Ecke, Drehmoment (monoton, konkav); ungleichmäßige Achsen, wiederholte Stützstellen,
  Quantisierung, leichtes Rauschen, 3 × 3 bis 24 × 24.
- **Speicherung:** u8, s8, u16, s16, u32, f32, beide Byte-Reihenfolgen, Skalierung und Versatz (nie voller
  Wertebereich), Ausrichtung.
- **Abbilder:** reine Tabellen, Datensätze mit Anzahl-Kopf und Achsen davor, Tabellen vor ihren Achsen,
  Zwillingstabellen ohne Lücke (Bank 1/2), Kennlinien mit Achse, Füllbytes, Text und **synthetische**
  codeähnliche Blöcke (Opcode-Vokabular, Registerfelder, Zeigerwörter – kein echter Befehlssatz). Rückgabe: Bytes und
  exakte Wahrheit (Adresse, Zeilen, Spalten, Typ, Byte-Reihenfolge, Achsen).
- **Schwere Negative** = falsche Lesarten derselben Bytes: Spalte ±1, Start ±1 Byte, eine Zelle, eine Zeile davor,
  andere Byte-Reihenfolge, anderer Typ, Zeilen/Spalten vertauscht, halbe Tabelle, zwei Tabellen verschmolzen, Achse
  als Kennfeld, Code als Kennfeld.
- **Hard Negative Mining:** `mine_hard(scores, rows, k)` – die am höchsten bewerteten Negative.
- Echte Tabellen kommen nur aus der jeweiligen Rolle in ein Abbild (Testtabellen nie in Trainingsabbilder).

## A – Analyse der ausgelieferten Modelle

### A.3 v110 und v113 auf den privaten Entwicklungsabbildern (Ablation, nur Auswertung)

58 Entwicklungsabbilder (MEVD17.2, MSD80; Rolle *development*, keine Trainingsfreigabe – nur gemessen, nichts
gelernt), Code `bfd274b` + Arbeitsstand, gleiche Einstellungen, nur das jeweilige Modell abgeschaltet:

| Konfiguration | Referenz | gefunden | exakt | teilweise | verwechselt | Typ richtig | Achsen richtig | Laufzeit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ausgeliefert (v110 + v113) | 52.508 | 43.432 | 35.276 | 2.025 | 4.117 | 33.936 | 34.741 | 698 s |
| ohne v110 | 52.508 | 43.428 | **35.278** | 2.014 | 4.122 | 33.938 | 34.743 | 661 s (−5 %) |
| ohne v113 | 52.508 | 43.425 | 35.267 | 2.037 | 4.111 | 33.927 | 34.732 | 651 s |

- **v110 (Synthetik-Modell):** Entfernen ändert 7 von 58 Abbildern minimal (+2 exakt, −4 gefunden) und spart 5 %
  Laufzeit. Auf offenen Tabellen erkennt es 3–5 % der richtigen Lesarten (F1 0,05–0,08). **Empfehlung: entfernen**
  (Entscheidung bei Ihnen; noch nicht umgesetzt).
- **v113 (Ranker):** Abschalten kostet 9 exakte Kennfelder von 35.276 (0,03 %). Nützlich, aber kaum wirksam – sein
  Gewicht im Scan ist klein (Stärke × 0,8 … 1,0), und die Auswahl hängt an der Kandidatenerzeugung (siehe C.4).
- Hinweis: Im Lauf „ausgeliefert“ wurden während der Messung Labordateien (nicht Scan-Code) geändert; die Provenienz
  meldet das (`source_changed`).

### A.4 Warum der Hybrid Fehlalarme senkt, aber Treffer verliert

Fehlalarmrate je falscher Lesart (Protokoll `image`, Mittel aus 3 Seeds):

| falsche Lesart | ohne KI | v113 | Hybrid (Merkmale + Abdruck) | MapNet (Kontext) | Fusion (gestapelt) |
|---|---:|---:|---:|---:|---:|
| eine Spalte mehr | 91 % | 24 % | 3 % | 3 % | 3 % |
| eine Spalte weniger | 77 % | 23 % | 16 % | 0 % | 0 % |
| Start +1 Byte | 39 % | 26 % | 8 % | 1 % | 1 % |
| Start +1 Zelle | 80 % | 72 % | 20 % | 5 % | 4 % |
| eine Zeile davor | 93 % | 62 % | 19 % | 1 % | 3 % |
| halbe Tabelle | 67 % | 47 % | 36 % | 5 % | 5 % |
| zwei Tabellen verschmolzen | 100 % | 69 % | 51 % | 51 % | 38 % |
| anderer Typ | 28 % | 15 % | 15 % | 15 % | 14 % |
| Zeilen/Spalten vertauscht | 32 % | 17 % | 17 % | 14 % | 14 % |
| Byte-Reihenfolge | 22 % | 4 % | 5 % | 5 % | 3 % |

Der Hybrid lernt aus Matrixwerten + 8×8-Abdruck eine engere Vorstellung von „glatter Fläche“: Er verwirft
Spalten-/Startfehler viel öfter als v113, verwirft aber auch echte, weniger glatte Tabellen (Trefferquote 0,50 gegen
0,90). v113 ist weit (hohe Trefferquote), aber kaum trennscharf zwischen Lesarten derselben Bytes. Die gelernte
Kombination beider (`fusion_v113_hybrid`) holt die Trefferquote nur teilweise zurück (0,52); erst die
**Kontextmerkmale** (MapNet) trennen die Lesarten, ohne echte Tabellen zu verwerfen. Verbleibende Schwächen aller
Modelle: verschmolzene Zwillingstabellen, anderer Typ, vertauschte Dimensionen.

## C – Prototypen BinaryNet, MapNet, Hybridbewertung

### C.1 Aufbau, Größe, Aufwand

| Komponente | Architektur | Größe | Training (CPU) | Inferenz |
|---|---|---:|---:|---:|
| BinaryNet `gbm_bytestats` | Gradient Boosting auf 20 Byte-Statistiken je 64-Byte-Fenster | 12.213 Baumknoten | 49 s (27.000 Fenster) | 0,44 ms/Fenster |
| BinaryNet `cnn_1d` | Einbettung 256×8, Faltung k5 (8→16), dilatierte Faltung k5 (16→16), Mittel+Max-Pooling, Dense (32→5); NumPy | **4.165 Gewichte** | 27 s | 0,09 ms/Fenster |
| MapNet `mapnet_gbm` | Gradient Boosting (Tiefe 3, 150 Runden) auf 20 Matrix- + 18 Kontextmerkmalen | 2.076 Knoten | 3–6 s je Faltung | 0,02 ms + Merkmale ≈ 0,3 ms je Lesart |
| MapNet `mapnet_bin_gbm` | wie oben + BinaryNet-Anteil „Tabelle“ | 2.058 Knoten | wie oben | + BinaryNet |
| Fusion gewichtet / gestapelt | Gewicht bzw. logistische Regression auf Scores, gelernt nur auf inneren Out-of-Fold-Scores | 1 bzw. 5 Parameter | < 1 s | – |

Vollständiger Laborlauf je Seed 24 min auf einem Windows-PC (16 Kerne, 4 Threads je Lauf), keine GPU, keine neue
Abhängigkeit (NumPy, scikit-learn nur im Labor). Spitzenspeicher (tracemalloc) beim BinaryNet-Training: GBM 16 MB, 1D-CNN 27 MB; Arbeitsspeicher des Laborprozesses im Schnelllauf ≈ 150 MB.

### C.2 Leckageschutz

- Einheit **Basistabelle**, Aufteilung nach **Familie** (Hyundai 5, Mazda 8, Honda+Ford 2, rusEFI-Testabstimmungen 8,
  gemeinsame Vorgaben 8 = 31 Kennfelder): jede Tabelle genau einmal Test, nie in Training derselben Faltung; Kodierungen,
  Abbilder und Negative entstehen erst nach der Aufteilung; synthetische Tabellen nur Training.
- Schwellen und Fusionsgewichte aus innerer gruppierter Kreuzvalidierung der Trainingsfamilien; **kein** Wert wurde
  an den Testfamilien eingestellt. Ränder der Lesart-Suche (C.4) vorab festgelegt.
- v113 hat 14 der 31 Tabellen im Training/Validierung gesehen; Spalte „ohne v113-Tabellen“ wertet nur die 17 übrigen.
- Der historische Holdout (105 Abbilder) wurde **nicht** verwendet; er bleibt Regressionsprüfung.

### C.3 Ergebnisse (Mittel aus 3 Seeds, 31 Testtabellen, Leave-one-family-out)

**Protokoll `image`** – richtige Lesart gegen falsche Lesarten derselben Bytes in erzeugten Abbildern
(schwere Negative):

| Kandidat | F1 | Präzision | Trefferquote | PR-AUC | **exakt Top-1** | F1 95 % | F1 auf 17 von v113 ungesehenen |
|---|---:|---:|---:|---:|---:|---|---:|
| ohne KI | 0,23 | 0,14 | 0,77 | 0,19 | 0,31 | 0,20–0,24 | 0,24 |
| v113 (ausgeliefert) | 0,40 | 0,26 | 0,90 | 0,42 | 0,42 | 0,35–0,44 | 0,37 |
| v110 (ausgeliefert) | 0,05 | 0,24 | 0,03 | 0,15 | 0,05 | 0,00–0,17 | 0,09 |
| ExtraTrees / GBM / MLP / LogReg (nur Matrix) | 0,34 / 0,44 / 0,22 / 0,34 | | | 0,33 / 0,38 / 0,16 / 0,30 | 0,45 / 0,47 / 0,06 / 0,38 | | |
| Hybrid (Matrix + Abdruck) | 0,36 | 0,29 | 0,50 | 0,33 | 0,38 | 0,33–0,49 | 0,37 |
| Ähnlichkeit kNN | 0,32 | 0,26 | 0,39 | 0,22 | 0,15 | | 0,36 |
| **MapNet** (Matrix + Kontext) | **0,67** | 0,62 | 0,72 | 0,69 | 0,79 | 0,57–0,71 | **0,68** |
| MapNet + BinaryNet | 0,67 | 0,61 | 0,75 | 0,70 | 0,80 | 0,58–0,72 | 0,68 |
| MapNet ExtraTrees / MLP | 0,57 / 0,28 | | | 0,49 / 0,22 | 0,66 / 0,22 | | |
| Fusion v113 + MapNet (gewichtet) | 0,66 | 0,64 | 0,69 | 0,68 | **0,84** | 0,54–0,73 | 0,62 |
| **Fusion gestapelt** (v113, ohne KI, Hybrid, MapNet) | **0,69** | 0,66 | 0,72 | **0,72** | 0,82 | 0,56–0,74 | 0,65 |
| Fusion v113 + Hybrid | 0,45 | 0,40 | 0,52 | 0,44 | 0,56 | 0,38–0,61 | 0,34 |

**Protokoll `encoding`** (Verfahren von 1.21, ohne Byte-Kontext; Vergleich mit den bisherigen Zahlen):

| Kandidat | F1 | Präzision | Trefferquote | PR-AUC | F1 95 % (Seed 1) | F1 auf 17 ungesehenen |
|---|---:|---:|---:|---:|---|---:|
| ohne KI | 0,33 | 0,21 | 0,77 | 0,39 | 0,30–0,36 | 0,34 |
| v113 | 0,68 | 0,55 | 0,89 | 0,71 | 0,64–0,76 | 0,65 |
| GBM | 0,66 | 0,62 | 0,71 | 0,76 | 0,54–0,77 | 0,65 |
| Hybrid | 0,68 | 0,67 | 0,68 | 0,74 | 0,60–0,80 | 0,66 |
| Fusion gestapelt | **0,73** | 0,66 | 0,82 | **0,78** | 0,63–0,82 | 0,67 |
| Fusion v113 + Hybrid | 0,69 | 0,64 | 0,76 | **0,82** | 0,60–0,78 | 0,65 |

Gegenüber 1.21 (7 feste Testtabellen, v113 F1 0,65) misst die Familien-Kreuzvalidierung auf 31 Tabellen v113 mit
0,68 – die alte Zahl war nicht geschönt. Ohne Byte-Kontext bringt kein neues Modell einen gesicherten Gewinn
(Intervalle überlappen); die Fusion verbessert die Rangordnung (PR-AUC 0,71 → 0,78–0,82).

**BinaryNet:** Der 1D-CNN ist kleiner (4.165 Gewichte) und 5× schneller, erkennt Tabellenbereiche besser
(F1 0,90 gegen 0,87), verwechselt aber Achsen/Kennlinien (F1 0,27 gegen 0,47); nach vorab festgelegtem Kriterium
(Makro-F1 auf synthetischer Validierung) gewinnt das Byte-Statistik-Modell (0,86 gegen 0,80). Als Zusatzmerkmal für
MapNet bringt BinaryNet keinen messbaren Gewinn (F1 0,67 = 0,67). Code-Bereiche sind synthetisch; diese Zahlen
gelten nur in der Generator-Domäne.

### C.4 Wirkung auf die vollständige Erkennung (echter Scanner)

**(a) Als Ranker im Scan** (wie v113 eingebunden, 62 erzeugte Abbilder mit je einer offenen Testtabelle, 744
Referenztabellen): ausgeliefert 195 exakt, ohne KI 189, MapNet statt v113 196, Fusion 196 – **kein messbarer
Unterschied**, MapNet kostet 0,3 s mehr je Abbild. Ursache (Messung `cand_probe`): der Scanner erzeugt die richtige
Lesart nur für **33 von 93** offenen Testtabellen; wird sie erzeugt, wählt er sie in 32 von 33 Fällen. Ein besserer
Ranker kann nur unter vorhandenen Kandidaten wählen.

**(b) Als Lesart-Suche** (`tools/reading_search.py`: um Kandidaten ohne eigenen Beleg Start ±1 Zeile, Spalten ±1,
Zeilen ±3 prüfen; ersetzen nur bei +0,10 Vorsprung und ≥ 0,50; vorab festgelegt; nie bei Kopf-Datensätzen,
Code-Belegen, Definitionen; Ersatz bleibt ungeprüft):

| | Referenz | Kandidaten | exakt | falsche Kandidaten | verlorene Tabellen | offene Testtabellen exakt |
|---|---:|---:|---:|---:|---:|---:|
| ausgeliefert | 1.005 | 1.061 | 280 | 523 | 467 | 39/93 |
| + MapNet-Lesart-Suche | 1.005 | 1.061 | **307 (+10 %)** | 517 | 461 | 41/93 |

824 Kandidaten durchsucht, 159 ersetzt, 15 wegen Überlappung nicht. Der Gewinn entsteht überwiegend an den
synthetischen Nachbartabellen (Generator-Domäne); an den echten offenen Tabellen +2. **Prüfung auf echten
OEM-Abbildern:** 8 private Entwicklungsabbilder (2 × MEVD17.2, 6 × MSD80, Kalibrierbereiche;
nur Auswertung, MapNet/BinaryNet ausschließlich mit offenen + synthetischen Daten trainiert, keine privaten Bytes
oder Merkmale im Training):

| | Referenz | gefunden | exakt | teilweise | verwechselt | Typ richtig | Laufzeit je Abbild |
|---|---:|---:|---:|---:|---:|---:|---:|
| ausgeliefert | 6.387 | 3.875 | 2.779 | 360 | 708 | 2.552 | 6–10 s |
| + MapNet-Lesart-Suche | 6.387 | 3.875 | **2.796 (+17, +0,6 %)** | 342 | 709 | 2.563 | 82–150 s |

4 Abbilder besser (+8, +5, +5, +1), 2 unverändert (MEVD17.2), 2 je −1 exakt (+1 verwechselt). 964 Kandidaten durchsucht, 230 ersetzt –
die meisten Ersetzungen treffen keine Referenz (Referenzen unvollständig), ihr Nutzen ist dort nicht messbar.
**Bewertung:** kleiner, aber echter Gewinn in der OEM-Domäne; die Laufzeit (×15) und zwei Verschlechterungen
machen die Suche in dieser Form **nicht auslieferbar**. Nächster Schritt: Suche nur bei unsicheren Kandidaten,
vektorisierte Merkmale, Prüfung auf allen 58 Entwicklungsabbildern.

### C.5 Fehlgeschlagene oder verworfene Versuche

- MLP (Matrix und MapNet): durchgehend schwach (F1 0,22–0,28 im Bildprotokoll), Schwellen instabil.
- kNN-Ähnlichkeit: kaum besser als ohne KI, größtes Modell (125.504 gespeicherte Werte).
- BinaryNet als MapNet-Merkmal: kein Gewinn; 1D-CNN unterliegt bei Achsen/Kennlinien.
- MapNet als Ranker im Scan: Modellgewinn kommt nicht an (Kandidatenerzeugung ist der Engpass).
- Erster Schnelllauf durch eigenes Zeitlimit abgebrochen (kein Bericht); wiederholt.

### C.6 Bewertung und offene Punkte

- **Echter Fortschritt auf Modellebene:** MapNet trennt die richtige Lesart von falschen Lesarten derselben Bytes
  deutlich besser als v113 (exakt Top-1 0,42 → 0,79–0,84, F1 0,40 → 0,67–0,69, auch auf den 17 von v113 nie
  gesehenen Tabellen 0,37 → 0,68). Der Vorteil kommt aus dem Byte-Kontext, den v113 nicht sieht.
- **Noch kein belastbarer Gewinn in der Pipeline auf OEM-Daten** (siehe C.4); **kein Modell wird ersetzt**, nichts
  wird ausgeliefert. v110-Entfernung empfohlen, nicht umgesetzt.
- Gültigkeit: echte Testtabellen stammen aus offenen Steuergeräten (rusEFI/FOME), die Abbilder um sie herum sind
  erzeugt; Kontextmerkmale können Generator-Eigenheiten mitlernen. Unbekannte Softwarestände innerhalb einer Familie
  sind mit diesen Daten nicht trennbar messbar.
- Nicht begonnen (Pakete D–G): kontrolliertes lokales Lernen, CodeNet/AxisNet/FunctionNet/MatchNet.


## Reproduktion

```
python -m ecu_studio.tools.data_catalog ml/data_catalog.json
python -m ecu_studio.tools.hybrid_lab --corpus ml/data/open_corpus_v1.json --out ERGEBNIS --seeds 1   # je Seed ≈ 24 min
python -m ecu_studio.tools.reading_search --corpus ml/data/open_corpus_v1.json --out ERGEBNIS --seed 1
```

Berichte dieses Stands: [`ml/reports/hybrid_lab_v1/`](../ml/reports/hybrid_lab_v1/) (Seeds 1–3, Lesart-Suche auf
erzeugten Abbildern). Private Messungen (Ablation, Lesart-Suche auf Entwicklungsabbildern) bleiben lokal; hier stehen
nur Zählwerte.
