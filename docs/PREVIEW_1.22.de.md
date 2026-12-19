# ECU Studio AI 1.22 · Entwicklungsvorschau

[English](PREVIEW_1.22.md) · [Roadmap](../ROADMAP.md) · [Offizielle Downloads](https://github.com/PCTestAdmin/ECU-Studio-AI/releases)

Diese Vorschau zeigt Arbeiten an 1.22. Die Aufnahmen zeigen dev1, die Messungen vergleichen dev1 und dev2. Die stabile Ausgabe ist weiterhin 1.21.0.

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
