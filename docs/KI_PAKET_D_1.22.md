# ECU Studio AI 1.22 – KI-Arbeitspaket D (in Entwicklung, nicht veröffentlicht)

Stand: Commit `54dbd1c` auf `feat/1.22-nextgen`. Alle Zahlen zu privaten Abbildern sind reine Auswertungen
(Summen, keine Dateinamen oder Inhalte). MapNet wurde ausschließlich mit dem offenen Korpus
(`ml/data/open_corpus_v1.json`) und synthetischen Abbildern trainiert. Private Daten dienten weder dem
Training noch der Schwellenwahl noch dem Hard Negative Mining. Schwellen (`MIN_SCORE` 0,50, `MARGIN` 0,10,
Vorschläge 0,70) standen vor der ersten privaten Messung fest.

Kurzfassung:

* **v110** ist aus der aktiven Erkennung genommen. Auf 163 Abbildern ging keine exakte Karte verloren, der Scan
  ist 12 % schneller. Mit `ECU_STUDIO_LEGACY_V110=1` lässt sich das alte Verhalten reproduzieren.
* Die **schnelle MapNet-Lesart-Suche** (opt-in, experimentell) bringt auf dem unabhängigen Holdout
  **+227 exakte Karten (231 gewonnen, 4 verloren)**, auf den Entwicklungsabbildern +159 (174/15). Die
  Zusatzzeit gegenüber rc2 beträgt +6 %. Die bisherige Lab-Suche war 10- bis 20-mal langsamer als der Scan.
* Die **KI-Kandidatengenerierung** (Tiefenscan) ist auf echten Daten gescheitert: 53 Vorschläge, 0 exakt.
* **MapNet als Ranker anstelle von v113** (nur Auswertung, nicht im Produktcode) liefert am Endstand zusätzlich:
  Holdout **+80 exakt (80/0)** und Dev +5 (7/2). Zusammen mit der Suche sind es auf dem Holdout **+302 (306/4)**.
  Der Ranker kostet aber +14 % Laufzeit, die Kombination +42 % gegenüber v1.22 ohne Suche. Mit v110 aktiv
  (Stand `cdd6c21`) war der Ranker dagegen schlechter (−9).

## D.1 v110 – Ablation auf einem sauberen Commit

Gemessen wurde aus einem unveränderten Worktree von `0b6fc6e` (Provenienz: `git_dirty=false`,
`source_changed=false`). Verglichen wurde einmal mit v110 und einmal ohne v110 (v113 bleibt aktiv).
„Gewonnen/verloren“ zählt einzelne Referenzkarten.

| Datensatz | exakt | gewonnen / verloren | Teiltreffer | Verwechslungen | Laufzeit |
|---|---:|---:|---:|---:|---:|
| Entwicklung (58) | 35.276 → 35.278 | 2 / 0 | 2.025 → 2.014 | 4.117 → 4.122 | −16 % |
| Holdout (105, nur Regression) | 56.688 → 56.688 | 0 / 0 | 3.291 → 3.289 | 9.150 → 9.155 | −9 % |
| Regressionsgruppe | exakt überall gleich | – | – | – | – |

Laufzeit ohne Parallellast (8 Abbilder): 64,2 s → 56,6 s (−12 %).

**Ursachen der zusätzlichen Verwechslungen.** v110 entscheidet nur zwischen konkurrierenden Record-Lesarten
(welcher Kopf bzw. welches Achsenpaar gewinnt):

* **MSD80:** In 9 verwandten Softwareständen gewinnt ohne v110 eine zu große Record-Lesart (30×24 bzw. 22×20
  über viele Objekte). Mit v110 stand dort eine kleinere, ebenfalls falsche Teillesart. Es ist eine Fehlerklasse,
  die mehrfach gezählt wird.
* **MEVD17.2:** Meist verschieben sich dieselben Fehlstellen um 4 Byte; netto ergibt das −4.
* **Holdout:** 8 neue und 3 weggefallene Verwechslungen (MSD80 +4, ME9 +1, MSV90 netto 0).
* **MS42 (Regressionsgruppe):** 3 Referenzen weniger überdeckt (Überdeckungs-Recall 46,5 → 45,1 %), 1 Fehlalarm
  weniger. Ohne v110 entstehen hier weniger, dafür größere Kandidaten. Die exakten Treffer bleiben gleich.

**Entscheidung:** Es ging keine einzige exakte Karte verloren. Den +10 Verwechslungen (rund 0,08 %) steht ein
schnellerer und einfacherer Scan gegenüber. Das gilt nicht als relevante Verschlechterung. v110 ist deshalb
standardmäßig aus (`core/precision.py`). Modell, Code und Dokumentation bleiben erhalten. v113 bleibt aktiv.

## D.2 Warum MapNet 60 richtige Lesarten fehlten (Kandidatendiagnose)

Werkzeug: `tools/candidate_diagnosis.py`. Es beobachtet jede Stufe von `scan_calibration_candidates` und
ordnet jeder Tabelle eines generierten Abbilds die erste Stufe zu, in der ihre exakte Lesart verloren geht. Echte
Tabellen stammen aus dem offenen Korpus (93 Tabellenvorkommen), die Umgebung ist synthetisch. Zusammenfassung:
`ml/reports/mapnet_v1/candidate_diagnosis_summary.json`.

| Ursache (93 echte Tabellen) | Anzahl | Art |
|---|---:|---|
| gefunden | 32 | – |
| nächster Kandidat: Start + Geometrie falsch | 29 | Korrektur |
| nächster Kandidat: nur Start falsch | 9 | Korrektur |
| nächster Kandidat: nur Geometrie falsch | 6 | Korrektur |
| Start + Geometrie + Zellbreite | 6 | Korrektur |
| Start + Geometrie + Byteorder | 3 | Korrektur |
| Geometrie + Breite / Geometrie + Byteorder | 2 | Korrektur |
| kein Kandidat im Bereich | 2 | Entdeckung |
| verworfen: widersprüchliches Muster / außerhalb Datenblock / in Strukturstufe verloren | 4 | Filter |

* **Korrektur statt Entdeckung:** 55 von 61 fehlenden Lesarten haben einen überlappenden Kandidaten mit falscher
  Lesart. Nur 2 haben gar keinen Kandidaten im Bereich.
* **Typische Fehler:** Zeilen fehlen (16×16 wird als 12–14×16 gelesen) und der Start ist um bis zu zwei Zeilen
  (32 Zellen) verschoben. Die nächsten Kandidaten sind meist Zeilenraster- (34) oder Rasterkandidaten (21).
* **Nach Layout:** Records werden in 20 von 36 Fällen gefunden, Tabellen mit Achsen dahinter in 8 von 35, Tabellen
  ohne Kopf in 4 von 22. In 13 Fällen wurde der Zählkopf eines Records nicht erkannt.
* **Synthetische Tabellen (998):** 258 gefunden, 371 mit Start + Geometrie falsch, 166 ohne Kandidat.
* **Vorfilter, Ranking und Ablehnung** verursachen nur 4 der Ausfälle. Die Ursache liegt fast immer bei den
  Rasterscannern selbst, nicht in einer zu strengen Vorauswahl.

Folgerung: Der wirksame Hebel ist die **Korrektur vorhandener Kandidaten** (Start, Zeilenzahl, Breite), nicht
eine flächige Neusuche.

## D.3 Schnelle MapNet-Lesart-Suche (`recognition/mapnet.py`)

Ablauf pro Kandidat. Bearbeitet werden nur reine Datenmuster-Kandidaten: ohne Code-, Struktur- oder
Definitionsbeleg, ohne verknüpfte Achsen und nie verifizierte.

1. **Günstige Stufe**, vektorisiert über alle Spaltenphasen:
   * Die Umgebung wird einmal dekodiert.
   * Für Spaltenzahl c−1, c und c+1 werden alle Starts und Zeilenzahlen bewertet: der Sprung an den Rändern
     gegen den mittleren und den größten inneren Zeilensprung.
   * Berücksichtigt werden nur Lesarten, die mindestens 50 % der ursprünglichen Bytes behalten.
   * Ist die eigene Lesart schon die beste, endet die Prüfung hier („sicher“).
2. **Modellstufe:**
   * Zu bewerten sind die Top-12 der günstigen Stufe, das Original und die andere Zellbreite.
   * MapNet bewertet alle Lesarten eines Abbilds in einem Batch.
   * Ersetzt wird nur, wenn die neue Lesart mindestens 0,50 erreicht, 0,10 über dem Original liegt, auch von der
     günstigen Stufe besser bewertet wird und nicht mit einem anderen Kandidaten überlappt.
   * Die Byteorder wird nicht variiert, weil sie aus der Architekturerkennung stammt.
   * Ergebnis ist ein Hinweis in den Notizen; der Kandidat bleibt ungeprüft.

Optimierungen gegenüber der Lab-Suche aus Paket C (82–150 s pro Abbild):

| Maßnahme | Wirkung |
|---|---|
| BinaryNet-Merkmal entfernt (Python-Fenster über das ganze Abbild, ohne Nutzen) | Hauptkosten entfallen |
| günstige Stufe vor dem Modell, vektorisiert (cumsum, laufendes Maximum über 3D-Arrays) | 13 → 7 ms pro Kandidat, Trefferquote unverändert |
| Bäume als flache Arrays, alle 250 Bäume gleichzeitig durchlaufen | 15 Lesarten: ~20 → 0,85 ms |
| Batch-Inferenz pro Abbild (Blöcke zu 256) | weniger Aufrufe |
| eigene Perzentil-/Medianfunktionen, Strukturmerkmale bitgleich nachgebaut | Merkmale 1,22 → 0,63 ms pro Lesart |
| Modell als geprüftes JSON (Bäume, kein Pickle, keine sklearn-Laufzeit) | 0,3 MB |

Laufzeit ohne Parallellast (8 Entwicklungsabbilder, ein Prozess):

| Konfiguration | Zeit | ggü. rc2 | Spitzenspeicher (tracemalloc) |
|---|---:|---:|---:|
| v1.21.0-rc2 | 64,2 s | – | 43,3 MB |
| v1.22 (ohne v110) | 56,6 s | −12 % | 43,3 MB |
| v1.22 + MapNet-Suche | 68,2 s | **+6 %** (+20 % ggü. v1.22 ohne Suche) | 67,1 MB |
| v1.22 + Suche + Tiefenscan | 77,7 s | +21 % | 67,3 MB |
| v1.22 + MapNet-Ranker statt v113 | 64,8 s | +1 % (+14 % ggü. v1.22 ohne Suche) | 43,3 MB |
| v1.22 + Ranker + Suche | 80,6 s | +26 % (+42 % ggü. v1.22 ohne Suche) | 67,1 MB |

Der Ranker bewertet jeden Kandidaten einzeln, also ohne Batch: 9.418 Aufrufe brauchen 23,8 s, rund 2,5 ms pro
Aufruf. Ein Teil davon wird durch die eingesparte v113-Inferenz ausgeglichen. Ein Batch-Ranking über alle
Kandidaten eines Abbilds wäre der naheliegende nächste Schritt; er ist nicht umgesetzt.

Die Suche kostet rund 1,45 s zusätzlich pro Abbild, die Lab-Suche aus Paket C kostete 82–150 s. Nur 4–5 % der
geprüften Kandidaten scheiden schon als „sicher“ aus. Dort liegt der nächste Hebel für die Laufzeit.

## D.4 Generatorabhängigkeit (Layout B)

`synth_maps.build_image_b` arbeitet mit anderen Platzierungsregeln:

* keine 0x00/0xFF-Füllung, Lücken mit Skalarkonstanten;
* Zählkopf als u8 oder mit Zeilen zuerst, Kopf hinter den Achsen, y-Achse vor x-Achse;
* gepackte Serien gleicher Spaltenzahl, Kennlinie direkt hinter der Tabelle;
* OEM-typische Größen.

MapNet wurde nur mit Layout A trainiert und auf A und B getestet (Leave-one-family-out, 31 echte Tabellen):

| | Layout A | Layout B |
|---|---:|---:|
| Top-1 (wahre Lesart am besten bewertet) | 0,70 | 0,72 |
| Detektion echte Tabellen exakt (Scan → Scan + Suche) | 15 → 18 (+3/−0) | 11 → 15 (+4/−0) |
| Detektion synthetische Tabellen | 94 → 120 (+27/−1) | 104 → 146 (+43/−1) |
| bereits richtige Lesarten verändert | 0/31 | 2/31 |

Auf B ist MapNet nicht schlechter, ein reines Erlernen von Generator-Artefakten ist also nicht erkennbar. Das
Restrisiko sind die 2 veränderten richtigen Lesarten im Hyundai-Fold auf B.

**Bekannte Schwächen** (Fehlalarme ≥ 0,5 je Fehlerart, Mittel über die Familien):

| Fehlerart | Layout A | Layout B |
|---|---:|---:|
| vertauschte Dimensionen | 12,5 % | 16,7 % |
| zusammengelegte Zwillinge | 8,3 % | 0 % |
| andere Byteorder | 3,2 % | 3,4 % |
| anderer Zelltyp | 1,2 % | 2,5 % |
| Achse als Tabelle / Code als Tabelle | 0 % | 0 % |

Nur 54 % (A) bzw. 63 % (B) der wahren Lesarten erreichen 0,5; MapNet ist also vorsichtig. Auf echten Daten
stammen die meisten Verluste aus Änderungen der Zeilenzahl (11 von 15), also aus Zwillingen.

## D.5 KI-Kandidatengenerierung (Tiefenscan, `ECU_STUDIO_EXPERIMENTAL_MAPNET_DEEP=1`)

**Begrenzung:** Vorschläge gibt es nur neben unerklärten Achsenpaaren.

* Achsenbeleg sind streng monotone u8/u16-Folgen mit 4–32 Punkten. Sie werden an Schrittsprüngen geteilt, und
  Zählerfolgen sowie Tabellenzeilen werden ausgeschlossen.
* Pro Paar werden die Lesarten davor und dahinter in beiden Orientierungen und drei Zelltypen betrachtet.
* Davon gehen nur die zwei glattesten, die vertauschte Variante und die mit dem besten Breitenkontrast ins Modell.
* Angenommen wird ab 0,70 und nur ohne Überlappung.

| Datensatz | Vorschläge | davon exakt | Wirkung | Zusatzzeit |
|---|---:|---:|---|---:|
| Labor A / B (synthetisch + offen) | 7 / 9 | 6 / 7 | synthetisch +6 / +7, echte Tabellen ±0 | ~+70 % |
| Entwicklung (58) | 25 | 0 | 25 neue Teiltreffer | +56 % (unter Last) |
| Holdout (105) | 28 | 0 | +8 Teiltreffer, +1 Verwechslung | +48 % (unter Last) |
| Negative Firmware (7) | 0 | – | keine neuen Funde | ~3× |

**Gescheitert.** Die Achsenpaar-Heuristik trägt auf echten Steuergeräten nicht, und ihre Vorschläge treffen nie
exakt. Empfehlung: nicht aktivieren. Der Code bleibt als opt-in-Experiment mit Tests erhalten und kann entfernt
werden.

## D.6 Vollständige Benchmarks

Konfigurationen:

| Konfiguration | Stand und Bedeutung |
|---|---|
| rc2 | Tag `v1.21.0-rc2`. Die Erkennung ist identisch mit `0b6fc6e` („v1.22 bisher“, v110+v113): 0 abweichende Abbilder auf Dev und Holdout. |
| ohne v110 | `54dbd1c`, Standard |
| Ranker | MapNet ersetzt v113 im Ranking (nur in der Auswertung, über einen Hook) |
| Ranker + Suche | beides zusammen |
| Suche | MapNet-Lesart-Suche |
| Tiefenscan | Suche + Generierung |

Die Qualitätsläufe liefen parallel; Laufzeiten daraus sind nicht vergleichbar, siehe D.3.

**Entwicklung (58 Abbilder, MEVD17.2 + MSD80):**

| | rc2 | ohne v110 | Ranker | Suche | Ranker + Suche | Tiefenscan |
|---|---:|---:|---:|---:|---:|---:|
| exakt | 35.276 | 35.278 | 35.283 | 35.437 | **35.442** | 35.437 |
| gewonnen / verloren ggü. ohne v110 | 0 / 2¹ | – | 7 / 2 | 174 / 15 | **181 / 17** | 174 / 15 |
| Teiltreffer | 2.025 | 2.014 | 2.018 | 1.881 | 1.879 | 1.906 |
| Verwechslungen | 4.117 | 4.122 | 4.116 | 4.096 | 4.096 | 4.096 |
| Typ richtig | 33.936 | 33.938 | 33.943 | 34.069 | 34.074 | 34.069 |
| Achsen richtig | 34.741 | 34.743 | 34.748 | 34.743 | 34.748 | 34.743 |
| Byteorder-Fehler² | 10 | 10 | 10 | 37 | 37 | 37 |

¹ rc2 hat gegenüber „ohne v110“ 2 exakte Karten weniger, sie gehen also mit v110 verloren. Der Ranker mit v110
aktiv (Stand `cdd6c21`) lag bei 35.267 (0 gewonnen / 9 verloren ggü. rc2).
² Die +27 Byteorder-Fehler sind neu exakt gewordene Karten, deren Byteorder schon der Scan-Kandidat falsch hatte
(vorher Teiltreffer/Verwechslung). MapNet ändert keine Byteorder.

Je Familie, ggü. ohne v110:

| Familie | Suche | Ranker | Ranker + Suche |
|---|---:|---:|---:|
| MEVD17.2 | +33 (40/7) | −2 (0/2) | +31 (40/9) |
| MSD80 | +126 (134/8) | +7 (7/0) | +133 (141/8) |

Gewinne nach Art der Änderung: Start + Zeilenzahl 125, Start + Geometrie 25, Zeilenzahl 14, Start 9. Verluste:
Zeilenzahl 11, Start + Zeilenzahl 4.

**Holdout (105 Abbilder, nur Regression, für keine Entscheidung benutzt):**

| | rc2 | ohne v110 | Ranker | Suche | Ranker + Suche | Tiefenscan |
|---|---:|---:|---:|---:|---:|---:|
| exakt | 56.688 | 56.688 | 56.768 | 56.915 | **56.990** | 56.915 |
| gewonnen / verloren ggü. ohne v110 | 0 / 0 | – | 80 / 0 | 231 / 4 | **306 / 4** | 231 / 4 |
| Teiltreffer | 3.291 | 3.289 | 3.236 | 3.057 | 3.001 | 3.065 |
| Verwechslungen | 9.150 | 9.155 | 9.150 | 9.160 | 9.163 | 9.161 |
| Typ richtig | 52.802 | 52.802 | 52.900 | 53.018 | 53.112 | 53.018 |
| Achsen richtig | 55.889 | 55.889 | 55.933 | 55.889 | 55.933 | 55.889 |
| Byteorder-Fehler² | 1.416 | 1.416 | 1.398 | 1.427 | 1.408 | 1.427 |

Je Familie, ggü. ohne v110, exakt (gewonnen/verloren):

| Familie | ohne v110 | Suche | Ranker | Ranker + Suche |
|---|---:|---:|---:|---:|
| Bosch ME9 | 413 | +34 (34/0) | +1 (1/0) | +35 (35/0) |
| Bosch MEVD17.2.3 | 29.230 | +29 (29/0) | +39 (39/0) | +68 (68/0) |
| Siemens MSD80 | 13.162 | +30 (30/0) | +4 (4/0) | +33 (33/0) |
| Siemens MSV90 | 13.883 | +134 (138/4) | +36 (36/0) | +166 (170/4) |

Ranker und Suche ergänzen sich fast vollständig: Auf dem Holdout bringt der Ranker zusätzlich zur Suche +75 (75/0),
auf Dev +5 (7/2). Beim Ranker allein steigen auch die richtigen Achsen (+44), weil er Kandidaten mit verknüpften
Achsen besser einordnet.

ME9 und MSV90 kommen im Entwicklungssatz nicht vor.

**Regressionsgruppe:**

* Mit Suche: MS42 exakt 22 → 40, Gruppenpaare 11 → 53.
* MS43: exakt unverändert, Gruppenpaar-Referenz 572 → 570.
* MSD80-I8A0S unverändert.
* Synthetische Struktur- und Negativkontrollen unverändert.
* Tiefenscan: identisch mit der Suche.
* Ranker: MS42 exakt 22 → 23, sonst unverändert.
* Ranker + Suche: MS42 exakt 22 → 42 (Gruppenpaar-Referenz 11 → 55, Fehlalarme 39 → 38, fehlende Referenzen
  117 → 113), MS43 exakt 197 → 198.

**Negative Firmware (FOME ×3, rusEFI ×2, Speeduino ×2):** Die Fundzahlen sind in allen Modi identisch: ohne v110,
Suche, Tiefenscan, Ranker und Ranker + Suche. Keiner dieser Modi erzeugt neue Funde.

**Offene Tabellen und synthetische Gegenbeispiele:** siehe D.4 (Labor:
`ml/reports/mapnet_v1/mapnet_lab.json`).


## D.7 Weitere Modelle

* **AxisNet: nicht begonnen.** Achsen sind bei exakt gefundenen Karten zu 99,86 % richtig (Dev 34.743/34.792,
  Holdout 55.889/55.969). Es gibt keinen messbaren Bedarf.
* **MatchNet: nicht begonnen.** Für die Zuordnung fehlt ein Fehlerbild mit konkretem Nutzen, das sich mit
  erlaubten Daten messen ließe.
* **FunctionNet: zurückgestellt**, weil verifizierte Funktionslabels fehlen.
* **Konkreter offener Bedarf:** Typprüfung bei Vorzeichen (2.470 Fehler im Holdout) und Byteorder (1.427). Das
  ist kein Gegenstand dieses Pakets.

## D.8 Fehlgeschlagene oder verworfene Versuche

| Versuch | Ergebnis |
|---|---|
| MapNet als Ranker statt v113, solange v110 aktiv war (`cdd6c21`) | Dev −9 exakt (0 gewonnen / 9 verloren). Ohne v110 ist der Ranker dagegen positiv (D.6): Die beiden Modelle vertragen sich nicht. |
| Kandidatengenerierung aus Achsenpaaren | auf echten Daten 53 Vorschläge, 0 exakt |
| Byteorder-Varianten in der Suche | im offenen Labor die unzuverlässigste Klasse; gestrichen, weil die Byteorder Architekturbeleg ist |
| günstige Stufe nur mit Mittelwert der Zeilensprünge oder ohne Überdeckungsgrenze | Trefferquote der wahren Lesart in Top‑K 27/89 statt 53/89 |
| geometrisches Mittel der Ränder | deutlich schlechter (51/179 statt 100/179 in Top‑6) |
| nur Glätte bzw. nur Breitenkontrast als Vorfilter der Generierung | vertauschte Dimensionen bzw. weniger Treffer |

Erst die erste vektorisierte Fassung der günstigen Stufe hatte einen Randfehler: Beide Ränder waren unbekannt und
erhielten den Höchstwert. Der Fehler wurde gefunden und behoben; Tests decken das ab.

## D.9 Integrationsempfehlung

1. **v110-Abschaltung** in 1.22 übernehmen (bereits Standard). Ist sie in 1.21 Stable gewünscht, braucht es eine
   eigene Freigabe; die Stable-Linie bleibt unberührt.
2. **MapNet-Lesart-Suche** für einen künftigen Standardmodus vorschlagen, nicht jetzt einschalten:
   * Der Nutzen ist auf einem unabhängigen Holdout über vier Familien belegt (+227 / −4).
   * Die Zusatzzeit liegt mit +20 % ggü. v1.22 ohne Suche (+6 % ggü. rc2) am oberen Rand des Ziels.
   * Der Speicher steigt um 24 MB.
   * Vor einer Freigabe sollten zwei Punkte geklärt sein: die Verluste durch Zwillinge (Zeilenzahl) und mehr
     „sichere“ Kandidaten in der günstigen Stufe, um die Laufzeit zu senken.
   * Das Modell wäre als eigene, geprüfte Datei (JSON, 0,3 MB) mitzuliefern.
3. **MapNet als Ranker anstelle von v113** als nächsten Kandidaten weiterverfolgen:
   * Auf dem Holdout ist er ohne einen einzigen Verlust (+80/0); zusammen mit der Suche ergibt das +302 (306/4).
   * v113 bleibt gemäß Vorgabe vorerst aktiv. Die Ablösung braucht eine eigene Freigabe.
   * Vorher muss das Ranking im Batch laufen: Einzeln kostet es +14 %, die Kombination mit der Suche +42 %
     gegenüber v1.22 ohne Suche. Das liegt über dem Ziel für einen Standardmodus.
   * Bis dahin passt die Kombination höchstens als optionaler „gründlicher“ Modus.
   * Im Produktcode gibt es den Ranker-Modus noch nicht, er existiert nur im Auswertungs-Hook.
4. **Tiefenscan** nicht aktivieren.

Ein KI-Vorschlag erzeugt in keinem Modus eine Schreibfreigabe. Die zentrale Schreibprüfung und die geschützten
Bereiche sind unverändert, und ersetzte Lesarten bleiben ungeprüft und gekennzeichnet.

## Reproduktion

```text
python -m ecu_studio.tools.mapnet_train --corpus ml/data/open_corpus_v1.json --out OUT
    # Labor + Modell, deterministisch; SHA-256 des Modells b164a76e…12fe
    # (= ml/reports/mapnet_v1/mapnet_v1_experimental.json)
python -m ecu_studio.tools.candidate_diagnosis --corpus ml/data/open_corpus_v1.json --out OUT
ECU_STUDIO_EXPERIMENTAL_MAPNET=<modell.json>       # Suche einschalten (Scan)
ECU_STUDIO_EXPERIMENTAL_MAPNET_DEEP=1              # zusätzlich Tiefenscan
ECU_STUDIO_LEGACY_V110=1                           # v110 wie in rc2
```
