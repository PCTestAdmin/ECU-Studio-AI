# Downloadstatistik und eigene automatische Downloads

Stand: 03.12.2026, ergänzt am 06.12.2026. Werkzeug:
[`src/ecu_studio/tools/release_assets.py`](../src/ecu_studio/tools/release_assets.py).

## Kurzfassung

- Der Downloadzähler von GitHub erhöht sich bei **jedem** Abruf einer Release-Datei, egal ob ein Mensch, ein Crawler
  oder unsere eigene Testautomatisierung sie lädt. Er kennt weder Nutzer noch Installationen.
- Unsere Release- und Installer-Tests haben ältere Versionen bisher **in jedem Lauf und in jedem Job neu
  heruntergeladen**. Ein großer Teil der öffentlichen Zahlen stammt deshalb nachweislich von uns selbst.
- Ab jetzt lädt die Automatisierung jede veröffentlichte Datei höchstens **einmal pro Cache-Eintrag**. Der Schlüssel
  des Eintrags ist an die SHA-256 der Datei gebunden, und jede Wiederverwendung wird erneut geprüft. Jeder eigene
  Abruf und jeder Cache-Treffer wird protokolliert.
- Pro neuer Veröffentlichung gibt es genau **einen kontrollierten Validierungsdownload** von Setup und ZIP über den
  öffentlichen Downloadweg. Er wird als eigener Validierungsdownload protokolliert.
- Die README nennt **keine Downloadzahl** mehr, und die Download-Badges sind dauerhaft entfernt (ein Test verhindert
  ihre Rückkehr). Die Zahlen stehen nur hier, als **Paketdownloads** (`…-setup.exe` + `…-windows-x64.zip`). Sie
  sind ausdrücklich keine Nutzer- oder Installationszahl.
- Bestehende Releases bleiben unverändert: keine gelöschten oder neu hochgeladenen Dateien, keine zurückgesetzten
  Zähler, keine geänderten Tags.

## Ursachen der überhöhten Zahlen

| Quelle | Was geladen wurde | je Lauf |
|---|---|---|
| Installer-QA (`qa/**`), 13 Modi × 2 Windows-Runner | in 10 Modi je Runner die Vorversion (`v1.20.0`, `v1.20.1`, `v1.21.0-rc2`); `Update` zusätzlich die ZIP, jeweils mit `.sha256` | 20 Pakete + 20 Prüfsummendateien |
| Release-Workflow (Tag und `release-dry-run/**`), `update-test` auf 2 Runnern | ZIP und Setup der letzten stabilen Version, Setup mit `.sha256` | 4 Pakete + 2 Prüfsummendateien |
| Shields-Badge „Downloads“ | zeigte die Summe **aller** Dateien, also auch der Prüfsummendateien | – |

Bei 21 Installer-QA-Läufen und 30 Release-Läufen mit Downloads zwischen dem 21.10. und dem 03.12.2026 kommt so
schnell eine dreistellige Zahl zusammen.

## Zahlen (GitHub-Zähler, Stand 03.12.2026)

| | Anzahl |
|---|---:|
| Alle Dateien (bisheriges Badge) | 939 |
| davon Prüfsummendateien (`.sha256`) | 362 |
| **Paketdownloads** (Setup + ZIP) | **577** (Setup 368, ZIP 209) |
| davon **nachweislich eigene automatische Downloads** (Untergrenze, siehe unten) | **352** |

Pro Version (Paketdownloads laut GitHub / davon nachweislich eigene CI-Downloads):

| Release | Setup | ZIP | Paketdownloads | eigene CI-Downloads (Untergrenze) |
|---|---:|---:|---:|---:|
| v1.21.0 | 3 | 2 | 5 | 0 |
| v1.21.0-rc2 (Vorabversion) | 14 | 2 | 16 | 8 |
| v1.21.0-rc1 (Vorabversion) | 10 | 10 | 20 | 6 |
| v1.20.1 | 116 | 78 | 194 | 116 |
| v1.20.0 | 119 | 19 | 138 | 122 |
| v1.19.1 | 52 | 38 | 90 | 78 |
| v1.19.0 | 9 | 12 | 21 | 2 |
| v1.18.2 | 8 | 6 | 14 | 2 |
| v1.18.1 | 6 | 5 | 11 | 2 |
| v1.18.0 | 2 | 2 | 4 | 2 |
| v1.17.0 | 10 | 5 | 15 | 2 |
| v1.16.4 | 2 | 5 | 7 | 2 |
| v1.16.3 | 2 | 5 | 7 | 2 |
| v1.16.2 | 1 | 4 | 5 | 2 |
| v1.16.1 | 3 | 4 | 7 | 2 |
| v1.16.0 | 2 | 6 | 8 | 2 |
| v1.15.0 | 9 | 6 | 15 | 2 |
| **Summe** | **368** | **209** | **577** | **352** |

Die aktuelle Tabelle erzeugt `python -m ecu_studio.tools.release_assets stats`. Das Werkzeug liest nur die
Release-Metadaten der API, und das zählt nicht als Download.

### Wie die eigenen Downloads ermittelt wurden

Grundlage sind die Protokolle aller 60 noch abrufbaren Läufe von Release-Workflow und Installer-QA
(21.10.–03.12.2026). Gezählt wurde je Job und Datei genau eine Meldung, die einen erfolgreichen Abruf belegt:

- Installer-QA: `Download <Version> geprüft: <Datei>`, also die Datei und ihre `.sha256`;
- Release-Workflow: `Installiert: <Version> -> Update auf …` für die ZIP und `Installiert: <Version>` für Setup
  und `.sha256`.

Das Ergebnis ist eine **Untergrenze**. Abrufe in Jobs, die vor dieser Meldung abbrachen, Läufe ohne verfügbares
Protokoll und manuelle Abrufe von Entwicklern sind nicht enthalten. Für `v1.21.0` sind zwei manuelle Prüfabrufe
nach der Veröffentlichung bekannt (je einmal Setup und ZIP).

Die übrigen Paketdownloads sind **nicht zugeordnet**. Sie sind ausdrücklich **keine nachgewiesenen externen
Downloads**. Darin können eigene Abrufe stecken, für die kein Protokoll mehr vorliegt, außerdem manuelle Abrufe,
automatische Abrufe Dritter (Crawler, Spiegel, Sicherheitsscanner) und Downloads von Nutzern. Eine bereinigte
Schätzung „echter“ Downloads wird hier bewusst **nicht** veröffentlicht. Falls sie später erscheint, ist sie
ausdrücklich als Schätzung gekennzeichnet.

Bei den Prüfsummendateien von `v1.19.1` übersteigen die rekonstruierten eigenen Abrufe (48) den öffentlichen
Zähler (37). Der Zähler von GitHub ist also nicht in jedem Fall vollständig. Für die Paketdateien liegt die
eigene Zahl bei jeder Datei unter dem öffentlichen Wert.

## Neue Regeln für die Automatisierung

1. **Kein Abruf ohne Bedarf.** Workflows verwenden `release_assets fetch` statt `gh release download`. Ein Test
   verhindert, dass `gh release download` oder `browser_download_url` wieder in einem Workflow auftauchen.
2. **Einmal pro Lauf.** Ein eigener Job lädt die benötigten Vorversionen einmal (`previous-release` im
   Release-Workflow, `previous-releases` in der Installer-QA) und gibt sie als Artefakt an alle Testjobs weiter.
   Die Testjobs dürfen nichts herunterladen (`--offline`). Fehlt eine gültige Kopie, schlägt der Job fehl.
3. **Cache mit gebundenem Schlüssel.** `release-assets-v1-<tag>-<16 Hex>`: Der Hash wird aus Dateinamen und den
   SHA-256-Digests gebildet, die GitHub beim Hochladen berechnet. Andere Bytes ergeben einen anderen Schlüssel.
   Eine neue Version hat ebenfalls einen anderen Schlüssel.
4. **Prüfung bei jeder Wiederverwendung.** Größe und SHA-256 jeder Kopie werden gegen den GitHub-Digest geprüft,
   jedes Paket zusätzlich gegen seine veröffentlichte `.sha256`. Eine beschädigte oder fremde Kopie wird verworfen
   und, wo das erlaubt ist, einmal neu geladen. Downloads landen erst in einer temporären Datei und werden nur nach
   bestandener Prüfung übernommen. Parallele Jobs auf derselben Maschine teilen sich die Kopie über eine Sperre.
5. **Cache-Pflege auf `main`** (`release-asset-cache.yml`, alle 6 Tage und manuell): Der Workflow hält die letzte
   stabile Version und die Vorversionen der Installer-QA im Cache des Standardzweigs. Tags und manuelle Läufe auf
   `main` (Installer-QA, Probelauf, ab 1.22 statt `qa/**`- und `release-dry-run/**`-Zweigen) dürfen von dort lesen. Ein Lauf mit Treffer lädt nichts, und jeder Zugriff verhindert die Verdrängung nach
   7 Tagen.
   Ein manueller Lauf mit `export` stellt die geprüften Kopien zusätzlich für einen Tag als Workflow-Artefakt bereit
   (z. B. für eine private, geschützte Testumgebung). Der Abruf eines Artefakts zählt nicht als Release-Download.
6. **Protokoll statt Telemetrie.** Jeder eigene Abruf, Treffer, verworfene Eintrag und Fehlschlag wird als
   JSON-Zeile festgehalten: Zeit, Repository, Version, Datei, Art, Ereignis, Bytes, Workflow, Job, Lauf und Zweck.
   Die Zusammenfassung steht im Job-Summary, die Protokolle bleiben 90 Tage als Artefakte `ledger-*` erhalten. Es
   werden keine Daten von Nutzern erfasst, und das Programm selbst sendet nichts.
7. **Genau ein Validierungsdownload je neuer Veröffentlichung.** Nach dem Veröffentlichen lädt
   `release_assets validate-download` Setup und ZIP einmal über den öffentlichen Downloadweg, so wie ein Nutzer sie
   bekommt (ohne Token). Beide Dateien müssen Byte für Byte dem Build und GitHubs Digest entsprechen. Gespeichert
   wird nichts. Die Prüfsummendateien werden dabei nicht geladen, ihre Digests prüft `verify-published`. Im
   Protokoll stehen diese Abrufe als `validation-download`, getrennt von den Test-Downloads (Artefakt
   `ledger-publish`). Eine bereits bestätigte Datei wird nie ein zweites Mal geladen (Regel 10).
8. **Ausfall des Caches.** Jeder Cache-Schritt läuft mit `continue-on-error`, ein nicht erreichbarer Cache-Dienst
   bricht also keinen Lauf ab. Wie sich die Jobs bei den einzelnen Cache-Zuständen verhalten, steht in der Tabelle
   unten.
9. **Installer-QA nur mit Cache.** Das Testgerüst (`.github/qa`, `installer-qa.yml`) liegt auf `main` und läuft
   ab 1.22 nur noch manuell („Run workflow“ auf `main`) auf dem Commit, auf dem der Lauf gestartet wurde (Eingabe
   `sha` als Kontrolle); es gibt keine `qa/**`-Zweige mehr. `installer_test.ps1` verlangt `-ReleaseCache` zwingend und lädt selbst nie ein Release.
   Ein Test der normalen Testsuite schlägt fehl, sobald ein Testgerüst wieder selbst herunterlädt oder eine Vorversion
   verwendet, die der Abrufjob nicht holt.
10. **Validierungsnachweis statt „Release existiert“.** Ob eine Veröffentlichung vollständig geprüft ist, steht im
    Validierungsnachweis des Releases, nicht in seiner bloßen Existenz. Details im Abschnitt
    [Wiederaufnahme](#wiederaufnahme-nach-unvollständiger-validierung).

### Wiederaufnahme nach unvollständiger Validierung

Der Veröffentlichungsjob hält jede Phase als Commit-Status auf dem Commit des Tags fest. Der Kontext lautet
`release-validation/<tag>/<phase>`, und der Link führt zum jeweiligen Lauf und Versuch. Sichtbar ist das auf GitHub
beim Commit und über `release_assets record`.

| Phase | gesetzt auf `success` nach | Beschreibung im Status |
|---|---|---|
| `published` | Entwurf, Veröffentlichung, Release-Guard, unveränderte andere Releases, Herkunftsnachweis und Digest-Vergleich mit dem Build | vollständige SHA-256 von Setup und ZIP (bestätigter Stand) |
| `download-setup`, `download-zip` | Validierungsdownload dieser Datei, gleich dem bestätigten Stand und GitHubs Digest | Anfang der SHA-256 |
| `offer` | reales Update-Angebot der vorherigen stabilen Version, angebotene Digests gleich dem bestätigten Stand | angebotene und installierte Version |

Bevor irgendetwas angelegt wird, stehen alle vier Phasen auf `pending`. Lässt sich das nicht setzen, wird nichts
veröffentlicht. Schlägt ein späterer Schritt fehl, setzt der Job alle noch offenen Phasen auf `failure`.

Ein erneuter Lauf für ein bestehendes Release, etwa über „Re-run failed jobs“, legt nichts an, ändert nichts und
lädt nichts hoch. `release_assets resume-plan` entscheidet allein anhand des Nachweises:

| Nachweis | Verhalten des erneuten Laufs | Downloads |
|---|---|---|
| alle Phasen `success` | nichts zu tun, Lauf erfolgreich | 0 |
| `published` bestätigt, Validierungsdownload offen | lädt nur die noch nicht bestätigte Datei, danach Prüfung des Update-Angebots, falls offen | nur die offene Datei |
| `published` bestätigt, nur `offer` offen | prüft nur das Update-Angebot | 0 |
| Digest einer Datei weicht vom bestätigten Stand ab | Abbruch: Datei wurde nachträglich verändert | 0 |
| `published` nicht bestätigt (`pending` oder `failure`) | Abbruch: Titel, Kennzeichnung, andere Releases oder Herkunft sind ungeprüft, also manuell prüfen | 0 |
| Release ist noch ein Entwurf | Abbruch, manuell prüfen | 0 |
| kein Nachweis (Release vor dieser Änderung veröffentlicht, z. B. v1.21.0, oder Tag auf anderen Commit verschoben) | Abbruch: „nicht als validiert behandelt“ | 0 |

Bezugspunkt bei der Wiederaufnahme ist der bei `published` festgehaltene Stand und nicht der Build des neuen
Versuchs. Bei „Re-run failed jobs“ ist das Build-Artefakt dasselbe, der Vergleich mit dem Build gelingt also
zusätzlich. Bei einem vollständig neuen Lauf wird neu gebaut. Ein abweichender Neubau wird dann nur gemeldet und nie
hochgeladen.

Zur Nachprüfung eines Releases ohne Nachweis gibt es keinen automatischen Weg. Erst nach einer manuellen Prüfung kann
der Eigentümer mit `release_assets mark` einen Nachweis setzen. Dabei muss die Beschreibung von `published` die
geprüften SHA-256 tragen. Erst danach holt ein erneuter Lauf die offenen Phasen nach. Jeder Statuswechsel bleibt
in der Statusliste des Commits sichtbar.

### Übernahme des Caches zwischen `main`, Tags und QA-Zweigen

GitHub lässt einen Lauf Caches seines eigenen Zweigs oder Tags und des Standardzweigs `main` lesen. Einträge anderer
Zweige sind für ihn nicht sichtbar. Damit ein Eintrag übernommen wird, müssen Schlüssel **und** Pfad
übereinstimmen, denn die Cache-Version hängt vom Pfad ab. Außerdem laufen alle beteiligten Jobs auf `ubuntu-latest`,
mit derselben Kompression.

| Eintrag | Pfad | Schlüssel aus | angelegt von | gelesen von |
|---|---|---|---|---|
| letzte stabile Version, Setup + ZIP | `release-cache/<tag>` | `release_assets key --pattern '*-setup.exe' --pattern '*-windows-x64.zip'` | `release-asset-cache.yml` (main) | `release.yml`, Job `previous-release` (Tags, `release-dry-run/**`) |
| v1.20.0 Setup, v1.20.1 Setup + ZIP, v1.21.0-rc2 Setup | `release-cache/<tag>` | gleiche Muster wie in `installer-qa.yml` | `release-asset-cache.yml` (main) | `installer-qa.yml`, Job `previous-releases` (`qa/**`) |

Ein Test vergleicht Muster und Pfade der drei Workflows. Der Schlüssel enthält die `.sha256`-Dateien, die `select`
zu jedem Paket hinzufügt, und ist von der Reihenfolge der Muster unabhängig. Bis `release-asset-cache.yml` auf
`main` liegt und einmal gelaufen ist, gibt es dort keine Einträge. Jeder neue Tag oder Zweig lädt die Vorversion
dann einmal und legt einen Eintrag nur für sich an.

### Verhalten bei Cache-Zuständen

| Zustand | Abrufjob (`previous-release(s)`, darf laden) | Testjobs (offline) |
|---|---|---|
| intakt | Treffer, kein Download | Treffer |
| abgelaufen oder verdrängt | lädt einmal und legt den Eintrag neu an | erhalten die geprüfte Kopie als Artefakt |
| beschädigt oder fremde Bytes | verwirft die Kopie und lädt einmal neu | Abbruch, kein Download |
| Cache-Dienst nicht verfügbar | Schritt wird übersprungen (`continue-on-error`), lädt einmal | erhalten die Kopie als Artefakt |
| Artefakt fehlt | – | Abbruch, kein Download |

Geprüft wird das an drei Stellen. Unittests mit einem nachgebildeten GitHub zählen jeden Dateiabruf. In jedem
Release- und QA-Lauf prüft `release_assets cache-check` auf einer Kopie des echten Eintrags vier Zustände (intakt,
abgeschnitten, fremde Bytes, leer). Ein Downloadverbot ist dabei erzwungen. Dazu kommen die Messläufe unten: Lauf 1
mit leerem Cache, die Läufe 2 und 3 mit Treffer.

### Isolierte Prüfung des vollständigen Veröffentlichungsplans

`tests/test_release_publish_simulation.py` führt die unveränderten Skripte des Jobs `publish` aus `release.yml` mit
bash gegen ein nachgebildetes GitHub auf dem eigenen Rechner aus. Ein lokaler Server stellt die Release-API und den
Downloadweg bereit und zählt jeden Download. Ein nachgebildetes `gh` legt Entwürfe an, veröffentlicht sie und prüft
Herkunftsnachweise. Es entstehen kein echter Tag, kein Release und keine Anfrage an GitHub: Das Token ist ein
Platzhalter, die gh-Konfiguration ist leer, das Repository existiert nicht, und der Test startet erst, wenn `gh`
nachweislich die Nachbildung ist. Geprüfte Abläufe:

| Ablauf | Erwartung (erfüllt) |
|---|---|
| stabile Version | Entwurf, dann veröffentlicht und „Latest“; andere Releases unverändert; genau 2 Downloads (Validierung von Setup und ZIP); die Vorversion bekommt die neue Version angeboten |
| Release Candidate | Pre-Release, „Latest“ unverändert; genau 2 Validierungsdownloads; der stabile Kanal bietet ihn nicht an |
| erneuter Lauf nach vollständiger Validierung | nichts angelegt, nichts geändert, kein Download, Lauf erfolgreich |
| Validierungsdownload der ZIP scheitert (502), dann „Re-run failed jobs“ | 1. Versuch: Setup bestätigt, ZIP und Angebot `failure`; 2. Versuch: nur die ZIP geladen, dann Angebot geprüft; insgesamt je Paket 1 Download, Release-Dateien unverändert |
| Update-Angebot scheitert (API liefert noch die alte Version), dann erneuter Lauf | 2. Versuch prüft nur das Angebot, 0 Downloads |
| Wiederaufnahme nach vollständigem Neubau (andere Bytes) | Bezug ist der bestätigte Stand; nur die offene Datei geladen; Neubau nur gemeldet |
| bestehendes Release ohne Nachweis (z. B. erneut gepushter Tag von v1.21.0) | Abbruch „nicht als validiert behandelt“, nichts geändert, kein Download, kein Status gesetzt |
| Veröffentlichung nicht bestätigt (anderes Release während der Veröffentlichung verändert), dann erneuter Lauf | 1. Versuch scheitert vor dem Validierungsdownload, alle Phasen `failure`; 2. Versuch: Abbruch, kein Download |
| Datei nach der Bestätigung auf GitHub ersetzt | erneuter Lauf bricht ab, kein Download |
| übrig gebliebener Entwurf | Abbruch, kein Download |
| auf dem Downloadweg veränderte Datei | Validierungsdownload schlägt fehl |

### Sicherheitsgrenzen

- Keiner dieser Workflows läuft bei `pull_request`. Caches aus Pull Requests sind bei GitHub ohnehin auf den PR
  beschränkt und können keinen Eintrag von `main` oder eines Tags ersetzen.
- Für Abruf und Prüfung reichen Leserechte (`contents: read`). Schreibrechte hat nur der Veröffentlichungsjob
  (Release, Herkunftsnachweis, Commit-Status des Validierungsnachweises), und der verwendet keinen Cache.
- Eine Kopie aus Cache oder Artefakt gilt erst nach der erneuten Prüfung gegen GitHubs Digest als gültig. Ein
  manipulierter Cache führt deshalb zu einem Fehlschlag oder einem neuen Abruf, nie zu einer ungeprüften Datei.
- Unverändert bleiben alle bisherigen Prüfungen: Firmware-Schutz, Versionsprüfungen, Installer-, Update-,
  Rollback- und Deinstallationstests, Release-Guard, Herkunftsnachweise und der Vergleich aller anderen Releases
  vor und nach der Veröffentlichung.

## Vier Arten von Prüfungen

| Art | Was | Download? |
|---|---|---|
| Prüfung des lokalen Builds | Build, Tests, Versionsangaben, Installer- und Update-Tests mit dem frisch gebauten Paket | nein |
| Prüfung der veröffentlichten Dateien | `release_assets verify-published`: Name, Größe und SHA-256 jeder veröffentlichten Datei gegen den Build (GitHub-Digest). Dazu `gh attestation verify` und der Release-Guard. | nein |
| Reales Update-Angebot | `release_assets offer`: Die Update-Logik der vorherigen stabilen Version (Quelltext ihres Tags) fragt die echte API ab. Sie muss die neue Version anbieten, und die angebotenen Digests müssen dem Build entsprechen. Ein Release Candidate darf auf dem stabilen Kanal nicht angeboten werden. | nein |
| Validierungsdownload | `release_assets validate-download`: Setup und ZIP der neuen Version einmal über den öffentlichen Downloadweg, Byte für Byte gegen Build und GitHub-Digest | genau einmal je neuer Veröffentlichung (2 Dateien) |
| Notwendige Downloads | Vorversionen für Update- und Installer-Tests (Installation von Setup/ZIP auf frischen Runnern) | höchstens einmal je Cache-Eintrag |

Jede Veröffentlichung prüft die veröffentlichten Dateien damit auf zwei Wegen. Ohne Download werden die SHA-256,
die GitHub über die gespeicherten Bytes berechnet, mit dem Build verglichen, dazu kommen Herkunftsnachweis und
reales Update-Angebot. Mit genau einem Download wird der tatsächliche öffentliche Weg geprüft. Wer die Dateien selbst prüfen will, kann sie wie bisher mit der `.sha256` vergleichen. Das ist in
[CHECKSUMMEN.md](CHECKSUMMEN.md) beschrieben.

## Ersparnis

| Lauf | vorher | nachher, ohne Cache-Treffer | nachher, mit Treffer |
|---|---|---|---|
| Installer-QA | 20 Pakete + 20 Prüfsummendateien | 4 Pakete + 4 Prüfsummendateien | 0 |
| Release-Workflow | 4 Pakete + 2 Prüfsummendateien | 2 Pakete + 2 Prüfsummendateien¹ | 0 |
| Veröffentlichung (nur Tag-Lauf) | – | 2 Validierungsdownloads (Setup + ZIP der neuen Version) | 2 |

¹ Neu wird auch die `.sha256` der ZIP geprüft, die vorher ungeprüft geladen wurde.

### Gemessen am 06.12.2026 (Zweige `qa/download-hygiene` und `release-dry-run/download-hygiene`)

| Lauf | Downloads laut Protokoll | Cache-Treffer | Änderung der GitHub-Zähler | früher für denselben Lauf |
|---|---:|---:|---:|---:|
| Installer-QA, 26 Jobs, 1460 von 1460 Prüfungen bestanden | 8 (4 Pakete + 4 Prüfsummendateien) | 40 | +8 | 40 |
| Release-Dry-Run, 1. Lauf (leerer Cache) | 4 (2 Pakete + 2 Prüfsummendateien) | 4 | +4 | 6 |
| Release-Dry-Run, 2. Lauf (Cache des Zweigs) | 0 | 4 | 0 | 6 |
| Release-Dry-Run, 3. Lauf (neuer Commit, Cache des Zweigs) | 0 | 4 | 0 | 6 |

Die Zähler aller 68 Release-Dateien wurden vor und nach den Läufen über die API abgefragt. Sie haben sich genau um
die protokollierten Downloads erhöht, und keine andere Datei hat sich verändert. Die zusätzlichen 18 Prüfungen der
Installer-QA (vorher 1442) sind die Cache-Prüfungen, eine je Abruf einer Vorversion. Der Job, der die Vorversionen
holt, braucht 16–23 s und läuft parallel zum Build. An der Gesamtlaufzeit ist kein Unterschied über die übliche
Streuung der Runner hinaus erkennbar.

Der Dry-Run endet erwartungsgemäß im Job `publish-plan` mit „Release v1.21.0 existiert bereits – veröffentlichte
Dateien werden nie ersetzt“, denn diese Version ist schon veröffentlicht. Der Test auf einem Windows-Runner deckte
zudem einen Wettlauf in der Dateisperre auf: Ein gerade gelöschtes `.lock` meldet unter Windows „Zugriff
verweigert“. Das gilt jetzt als „belegt“, ein Regressionstest deckt den Fall ab.

## Grenzen

- Der Zähler von GitHub lässt sich weder filtern noch korrigieren. Die bisherigen Zahlen bleiben, wie sie sind.
- Die eigenen Downloads vor dieser Änderung sind nur als Untergrenze aus den noch vorhandenen Protokollen
  rekonstruierbar.
- Manuelle Abrufe, etwa zur Prüfung einer Veröffentlichung, erhöhen den Zähler weiterhin. Sie sollten über die API
  (Digest) statt über einen Download erfolgen.
- Die Cache-Pflege wirkt erst, wenn `release-asset-cache.yml` auf `main` liegt. Bis dahin lädt jeder neue Tag und
  jeder neue `qa/**`-Zweig die Vorversionen einmal. GitHub verdrängt Cache-Einträge nach 7 Tagen ohne Zugriff
  oder bei mehr als 10 GB pro Repository.
- Ältere `qa/**`-Zweige mit dem früheren Testgerüst laden weiterhin selbst, falls jemand sie erneut pusht. Sie
  werden nicht mehr verwendet.
- Der Validierungsdownload jeder neuen Veröffentlichung erhöht den Zähler um je 1 für Setup und ZIP. Er steht im
  Protokoll und ist so herausrechenbar. Ob ein abgebrochener Download bei GitHub mitgezählt wurde, lässt sich nicht
  feststellen. Er steht als `download-failed` im Protokoll.
- Den Validierungsnachweis kann jeder mit Schreibrecht auf Commit-Status setzen. Er ist ein nachvollziehbares
  Protokoll, kein Schutz gegen Personen mit Schreibrechten im Repository.
- Die isolierte Prüfung bildet GitHub nach. Ob GitHub selbst sich so verhält, zeigt erst die nächste echte
  Veröffentlichung, deren Protokoll die Schritte einzeln belegt.
- Downloads echter Nutzer durch den Updater des Programms sind echte Downloads und bleiben unverändert.
