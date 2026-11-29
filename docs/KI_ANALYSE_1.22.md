# KI in ECU Studio AI – Bestandsaufnahme und Trainingspipeline (1.22.0, in Entwicklung)

Stand: 29.11.2026, Zweig `feat/1.22-nextgen` (Basis `v1.21.0-rc2`, `0df29ee`). Nichts hiervon ist veröffentlicht.
Kein Modell wurde ersetzt oder neu ausgeliefert.

## 1. Was ist gelernt, was ist Regel?

Die Kennfelderkennung ist **überwiegend regelbasiert**. Gelernte Teile sortieren nur um; keiner entscheidet allein,
ob ein Fund erscheint, wie er heißt oder ob er bearbeitet werden darf.

| Baustein | Art | Wirkung im Scan | Daten | Status rc2 |
|---|---|---|---|---|
| Codebelege (C16x-Verweise, TriCore-Interpolationsaufrufe, Zeigertripel, Direktlade-Regel) | Regel | erzeugen Funde mit Code-Beleg, gewinnen Überlappungen | Entwicklungsdaten (MEVD17.2, MSD80), Holdout nur Regression | aktiv, TriCore experimentell |
| Datensätze (Kopf, Achsen, Kennlinien) | Regel | Strukturbeleg | wie oben | aktiv |
| Datenmuster (`pitch`, `raster`) mit `precision.surface_evidence` | Regel (feste Schwellen) | Vermutungen, Filter gegen Rauschen | historisch | aktiv |
| Datentyp, Achsidentität, Funktionshypothesen | Regeln mit Belegpunkten | Prüfhilfen, „?“ | Entwicklungsdaten | aktiv (siehe Stable-Plan E1) |
| `structure_rejector_v110.json` | **gelernt**: ExtraTrees 24 Bäume, 20 Merkmale | Stärke × (0,88 + 0,12·Score), entfernt nichts | nur synthetische Flächen | aktiv |
| `calibration_ranker_v113.json` | **gelernt**: ExtraTrees 32 Bäume, Tiefe 6 | Stärke × (0,8 + 0,2·Score), entfernt nichts | 27 entduplizierte rusEFI-Tabellen (GPL-3.0) + erzeugte Negative | aktiv |
| `candidate_model.json` (log. Regression), MS43-Strukturmodell, Quotentabelle | gelernt / kalibriert | – | Herkunft nicht nachweisbar | **entfernt seit 1.19.0** ([Modellkarte § 2d/2e](MODELLKARTE.md)) |
| „KI · Strukturmodell aus realer BIN trainieren“ (`recognition/ml.py`, `safe_classifier.py`) | gelernt, lokal beim Nutzer | nur im Menü auf Befehl, nur für dessen eigene Daten | Nutzerdaten, bleiben lokal | Werkzeug, nicht im Standard-Scan |

Inferenz beider aktiver Modelle: eigener JSON-Baumleser (`StructureRejector.assess`, kein Pickle, Größen- und
Strukturprüfung beim Laden), 0,67–0,72 ms je Fläche in Python, Dateigröße 130 KB bzw. 41 KB.
Versionierung: Dateiname mit Version, `training_hash` (SHA-256 aus Korpus, Aufteilung und Seed),
Kennzahlen im Modell (`metrics`). Der Ranker wird nur geladen, wenn sein `ranking_release_gate` gesetzt ist.

## 2. Schwächen der bisherigen Trainings

- **Sehr wenig unabhängige Daten:** Der Ranker sieht 9 Trainings-, 4 Validierungs- und 7–8 Testtabellen
  (Basistabellen); die 320 „Holdout-Beispiele“ sind Kodierungen derselben 8 Tabellen.
- **Leichte Negative:** Gemischte Werte, Rauschen und verschobene Zeilen sind leicht zu erkennen. Die Fehler eines
  echten Scans sind andere: falsche Spaltenzahl, falsche Byte-Reihenfolge, um ein Byte verschobener Start.
- **Kein Training an OEM-Daten:** Keine rechtmäßig nutzbaren Paare mit Trainingsfreigabe. Die privaten Referenzen
  eines Datengebers (MEVD17.2, MSD80, MSV90, ME9) haben **keine Trainingsfreigabe** und werden nicht genutzt.
- **Kein gemeinsamer Ablauf:** Zwei Trainer mit eigener Aufteilung und eigenen Kennzahlen, ohne Vergleich mit der
  Erkennung ohne KI.

## 3. Neue reproduzierbare Pipeline (`tools/ml_pipeline.py`)

```
python -m ecu_studio.tools.ml_pipeline ml/manifests/structure_rusefi_v1.json --out ERGEBNIS --seeds 1 2 3
```

1. **Manifest** (`ml/manifests/*.json`): Quelle mit SHA-256, Lizenz, Herkunft, `training_allowed`; jede Quellgruppe
   genau einer Rolle (train/validation/test), **vor** der ersten Auswertung eingefroren (`frozen`). Quellen ohne
   Freigabe werden für train/validation abgelehnt; eine geänderte Quelldatei bricht ab.
2. **Leckageschutz:** Gruppen nie in zwei Rollen; Tabellen, die einer Testtabelle (oder train einer
   Validierungstabelle) nahezu gleichen, werden entfernt; Kodierungen und Negative entstehen erst nach der Aufteilung
   (eigener Seed je Rolle); identische Merkmalszeilen zwischen Rollen müssen 0 sein.
3. **Negative in zwei Klassen:** „leicht“ (wie bisher) und **„schwer“** – falsche Lesarten derselben Bytes
   (Spalte zu viel, Byte-Reihenfolge, Start ein Byte versetzt).
4. **Kandidaten:** Erkennung ohne KI (`surface_evidence`), die zwei ausgelieferten Modelle (eingefroren), logistische
   Regression, ExtraTrees, Gradient Boosting, kleines MLP, Hybrid (Merkmale + 8×8-Flächenabdruck), Ähnlichkeit
   (k-nächste Nachbarn).
5. **Auswertung:** Schwelle nur auf Validierung (max. F1), Test einmal; Präzision, Trefferquote, F1, balancierte
   Genauigkeit, PR-AUC, ROC-AUC, Fehlalarmrate je Negativart, 95-%-Intervall durch Ziehen ganzer Basistabellen,
   Abstand Training/Validierung (Überanpassung), Laufzeit, Modellgröße; Commit, Versionen, Seed, Manifest-Hash.
6. **Keine Auslieferung:** Die Pipeline schreibt nie nach `recognition/data`.

Tests: `tests/test_ml_pipeline.py` (Freigabe, geänderte Quelle, fehlende Rolle, Duplikat-Entfernung,
schwere Negative, Schwellenwahl).

## 4. Ergebnis auf rechtmäßigen Daten (rusEFI, 3 Seeds)

Aufteilung wie beim ausgelieferten Ranker (Vergleichbarkeit): train 26october/january_tune/test-CurrentTune
(9 Tabellen), validation mazda (4), test honda/hyundai (7). 2 Trainingstabellen entfernt (Duplikat einer Testtabelle).

| Kandidat | F1 Test | Präzision | Trefferquote | PR-AUC | F1 gegen schwere Negative | F1 95 % (Seed 1) |
|---|---:|---:|---:|---:|---:|---|
| ohne KI (`surface_evidence`) | 0,33 | 0,21 | 0,71 | 0,53 | 0,47 | 0,25–0,39 |
| **ausgelieferter Ranker v113** | **0,65** | 0,52 | 0,86 | **0,66** | **0,70** | 0,53–0,81 |
| ausgeliefertes Synthetik-Modell v110 | 0,20 | 0,40 | 0,13 | 0,28 | 0,23 | 0,00–0,45 |
| logistische Regression | 0,48 | 0,60 | 0,53 | 0,59 | 0,55 | 0,09–0,56 |
| ExtraTrees 32×6 (neu trainiert) | 0,57 | 0,54 | 0,61 | 0,57 | 0,65 | 0,37–0,90 |
| Gradient Boosting | 0,55 | 0,52 | 0,60 | 0,61 | 0,64 | 0,49–0,78 |
| MLP (16) | 0,48 | 0,69 | 0,45 | 0,62 | 0,52 | 0,09–0,64 |
| Hybrid (Merkmale + Abdruck) | 0,53 | 0,62 | 0,48 | 0,63 | 0,57 | 0,38–0,88 |
| Ähnlichkeit (kNN) | 0,35 | 0,34 | 0,37 | 0,24 | 0,44 | 0,06–0,43 |

Fehlalarmrate gegen schwere Negative (Mittel über Seeds): ohne KI „Spalte zu viel“ 92 %, Ranker 24 %, Hybrid 4 %;
Byte-Reihenfolge/Byte-Versatz ohne KI 21 %, Ranker 17 %, Hybrid 7 %.

**Bewertung:**
- Der ausgelieferte Ranker bleibt der beste Kandidat (höchstes F1 und PR-AUC, stabil zwischen Validierung 0,67 und
  Test 0,65). Kein neuer Kandidat ist besser; **kein Modell wird ersetzt.**
- Neu trainierte Modelle erreichen auf Validierung 0,72–0,95 F1, auf Test nur 0,48–0,57, und ihre Schwellen springen
  zwischen Seeds (z. B. MLP 0,01–0,99). Das ist **Überanpassung an vier Validierungstabellen**; Datenmenge, nicht
  Architektur, begrenzt.
- Die gelernten Modelle senken Fehlalarme bei schweren Negativen deutlich gegenüber der Regel allein. Der Hybrid
  ist hier am besten, verliert aber Trefferquote. Ein Ansatz für 1.22: schwere Negative ins Ranker-Training
  übernehmen – erst prüfen, wenn mehr Testtabellen vorliegen.
- Das synthetische Modell v110 trägt auf echten Tabellen nichts bei (Trefferquote 13 %). Wegen seines kleinen
  Gewichts (±6 %) ist es unschädlich; Vorschlag für 1.22: entfernen (mit Ablation auf den Erkennungsdaten).
- **Gültigkeit:** rusEFI-Tabellen sind keine OEM-Kennfelder; die Testmenge sind 7 Basistabellen. Das ist ein
  Vergleich der Verfahren, keine Gütezahl für Bosch/Siemens.

## 5. Nicht durchgeführt, mit Grund

| Punkt | Grund |
|---|---|
| Training mit privaten Firmware-/Referenzdaten | keine ausdrückliche Berechtigung |
| 1D-CNN | keine Deep-Learning-Abhängigkeit im Projekt; bei 9 Trainingstabellen nicht sinnvoll messbar |
| Open-Set-Klassifikation | betrifft Funktionsnamen, nicht die Strukturfrage; offene Messung siehe ENTWICKLUNG_NEXTGEN § 11.7 (verdeckte Funktionen: nur falsche Namen) |
| Speeduino-Abstimmungen | CC BY-NC 4.0, Nutzung für ein ausgeliefertes Modell rechtlich ungeklärt |
| OEM-Kandidaten aus echten Scans als Trainingsdaten | benötigt Paare mit `training_allowed` (Werkzeug `build_candidate_dataset` vorhanden) |

## 6. Nächste Schritte

1. Weitere rechtmäßige offene Quellen ins Manifest (z. B. weitere rusEFI/FOME-Abstimmungen mit eigener Gruppe),
   vorher Rollen einfrieren.
2. Ablation „ohne Synthetik-Modell v110“ auf Entwicklungsdaten und Holdout (Regression).
3. Mit Freigabe des Datengebers: Kandidaten aus echten Scans (Merkmale, keine Bytes) als eigene Quellart, gruppiert
   nach Firmware und Linie.
