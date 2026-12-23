# ECU Studio AI 1.22 · Entwicklungsvorschau

[English](PREVIEW_1.22.md) · [Roadmap](../ROADMAP.md) · [Offizielle Downloads](https://github.com/PCTestAdmin/ECU-Studio-AI/releases)

**1.22 ist noch nicht veröffentlicht.** Die stabile Version ist 1.21.0. Die Bilder zeigen dev1.
Die russische Oberfläche einschließlich Installer ist in Arbeit. Die maschinell vorbereitete Übersetzung
benötigt noch eine fachliche Prüfung durch Muttersprachler. Im Community Center zeigen Zeichenzähler die Eingabegrenzen an.

### Stand vom 23. Dezember 2026 · dev5 und dev6

Beide Entwicklungsstände fanden beim optionalen Tiefenscan 483 von 1.385 Referenzkennfeldern exakt.
Dabei zählen Startadresse, Zellbreite und beide Dimensionen. Vertauschte Zeilen und Spalten gelten
als dasselbe Layout. Nur 226 der 287 verknüpften Achsenpaare stimmten mit der Referenz überein.
470 weitere Vorschläge waren Fehlfunde, 902 Kennfelder fehlten. Die Präzision lag bei 50,68 %, der Recall
bei 34,87 % und der F1-Wert bei 41,32 %. Das Standardmodell bleibt v113.

Im Basismodus sank der mittlere Kalibrierungsfehler der Offline-Auswertung (ECE) von 0,01801 auf 0,01690.
Der Brier-Score stieg von 0,10655 auf 0,10675. Er bewertet die quadratische Abweichung jeder einzelnen
Wahrscheinlichkeit vom tatsächlichen Ergebnis. Bei beiden Maßen sind kleinere Werte besser.
Die Ergebnisse zeigen daher keine durchgängige Verbesserung.

Die 96 synthetischen Testbilder dieser Reihe unterscheiden sich von den früheren Reihen.
Für die Kalibrierung dienten 48 separate Bilder. Daraus lässt sich keine Trefferquote für echte
Steuergeräte und keine Freigabe zum Schreiben einer Firmware ableiten.
Eine türkische Übersetzung wird separat erprobt. Sie ist im Programm deaktiviert.

### Frühere Messung im Dezember 2026 · dev3 und dev4

Auf 96 neuen synthetischen Bildern fanden die Tiefenscans von dev3 und dev4 jeweils 515 von 1.436
Referenzkennfeldern exakt. Beide lieferten 490 Fehlfunde. Von 320 exakten Treffern mit zwei verknüpften
Achsen waren 232 Achsenpaare richtig zugeordnet.

Der erwartete Kalibrierungsfehler der Offline-Auswertung sank von 0,096 auf 0,068.
Er misst, wie weit die prognostizierten Trefferquoten in zehn Gruppen im Mittel von den beobachteten
Quoten abweichen. Kleinere Werte sind besser. Die Kalibrierung verwendete 48 getrennte Bilder.
Im zusätzlichen Zeitvergleich war dev4 rund 0,6 % langsamer. Die gemessene Python-Speicherspitze stieg
auf sechs Testbildern von 3,84 auf 4,45 MiB. Der ältere Vergleich unten verwendet andere Bilder.
Beide Tests erlauben keine Aussage zur Genauigkeit auf realer Firmware.

## Community Center

Die Übersicht führt zu Fehlerberichten, Funktionswünschen und Rückmeldungen zur Kennfelderkennung.
Eine GitHub-Anmeldung ist freiwillig. Entwürfe lassen sich lokal vorbereiten.

![Dunkle Ansicht des Community Centers mit den Kategorien und getrenntem Meldeweg für Sicherheitsprobleme](images/community/de-dark-home.png)

Vor dem Teilen kannst du Text und Daten der Meldung prüfen. Das Beispiel zur Zoomstufe ist frei erfunden.
Die Aufnahmen entstanden ohne Anmeldung. Es wurde keine Meldung versendet.

![Helle Ansicht mit einem Beispiel zum Zoom und der vollständigen Vorschau rechts](images/community/de-light-bug.png)

GitHub-Issues sind öffentlich. Lass Namen, Dateipfade, Zugangsdaten, Firmware und vertrauliche Informationen weg.
Für Sicherheitsmeldungen gilt der [vertrauliche Meldeweg](../SECURITY.md).
Die Anmeldung mit einem externen Konto sowie die Übermittlung einer Meldung müssen noch separat geprüft werden.

## Synthetischer Vergleich

96 künstlich erzeugte Speicherabbilder aus zwei Layoutgeneratoren enthalten 1.357 bekannte zweidimensionale Kennfelder.
Die Erkennung sah nur die Bytes. Alle Verfahren liefen auf denselben Bildern. v113 bleibt Standard.
Die experimentelle Lesart-Suche prüft alternative Grenzen und Datentypen. Der Tiefenscan ergänzt Vorschläge neben Achsenpaaren.
Beide Experimente sind standardmäßig deaktiviert.

| Verfahren | Exakt | Fehlfunde | Precision | Recall | F1 | Ø ms/Bild |
|---|---:|---:|---:|---:|---:|---:|
| Standard mit v113 | 340 | 722 | 32,02 % | 25,06 % | 28,11 % | 447 |
| Lesart-Suche dev2 | 438 | 481 | 47,66 % | 32,28 % | 38,49 % | 560 |
| Tiefenscan dev1 | 460 | 566 | 44,83 % | 33,90 % | 38,61 % | 813 |
| Tiefenscan dev2 | 482 | 486 | 49,79 % | 35,52 % | 41,46 % | 812 |

Auf denselben Testbildern fand der Tiefenscan in dev2 22 zusätzliche Kennfelder exakt und lieferte 80 Fehlfunde weniger.
Alle zusätzlichen Treffer stammen aus einem der beiden Generatoren. 875 Kennfelder blieben ohne exakten Treffer.
Von 303 exakten Treffern mit verknüpften Achsen hatten 218 das richtige Achsenpaar. Bei acht separaten Testbildern
mit einfachen Zählfolgen ergaben alle Verfahren jeweils insgesamt 81 Fehlfunde.

Ein exakter Treffer erfordert Startadresse, beide Dimensionen in beliebiger Reihenfolge und Zellbreite.
Jedes Layout zählt höchstens einmal. Auch teilweise überlappende Vorschläge können als Fehlfund zählen.
Precision ist der Anteil exakter Treffer an allen Vorschlägen, Recall ihr Anteil an den Referenzen.
F1 ist das harmonische Mittel beider Werte. Die Quoten beruhen auf den aufsummierten Anzahlen.

**Grenzen der Messung.** Die Testbilder wurden von Trainings- und Entwicklungsbildern getrennt.
Ähnliche künstliche Strukturen können dennoch in mehreren Gruppen vorkommen. Eine exakte Geometrie bestätigt weder
Vorzeichen, Bytefolge und Achsen noch physikalische Skalierung oder Funktion. Die Laufzeiten sind lokale Messwerte
mit geladenem Modell. Bei sechs separat wiederholten Bildern lag der höchste mit `tracemalloc` erfasste Wert
bei rund 4,03 MiB je Verfahren. Der gesamte Prozess benötigt mehr Speicher.
Diese Ergebnisse lassen sich nicht auf reale Steuergeräte übertragen und sind keine Freigabe zur Bearbeitung.
