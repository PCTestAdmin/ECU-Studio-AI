# Lieferkette und Workflows (S6)

Stand: 08.12.2026 (Entwicklung 1.22.0). Prüfung: `tests/test_workflow_security.py`.

## Abhängigkeiten

| Datei | Wofür | Installiert mit |
|---|---|---|
| `packaging/requirements-lock-windows.txt` | Release-Build (CPython 3.13 x64): Laufzeit + Build + QA | `build_release.ps1`: `pip install --require-hashes` |
| `requirements/test-lock-windows-py311.txt`, `-py312.txt` | CI-Tests (`tests.yml`) | `pip install --require-hashes`, danach das Projekt mit `--no-deps` |
| `requirements/security-tools-lock-linux-py312.txt` | pip-audit, CycloneDX (`security.yml`) | `pip install --require-hashes` |

Jede Zeile hat eine feste Version und SHA-256-Prüfsummen. Ein ausgetauschtes oder neu hochgeladenes Paket bricht
die Installation ab. Die CI-Tests verwenden dasselbe PySide6 wie der Release-Build. NumPy 2.5 setzt Python 3.12
voraus, deshalb verwendet Python 3.11 NumPy 2.4.

Lock-Datei erneuern (bewusste Versionsänderung, eigener Pull Request):

```
uv pip compile <Liste mit festen Versionen> --generate-hashes --python-version 3.13 --python-platform x86_64-pc-windows-msvc
```

Danach `security.yml` manuell auf dem Commit laufen lassen (pip-audit).

Nicht gesperrt sind `pip install --upgrade pip` auf den Runnern und das Build-Backend für `pip install -e .`
(setuptools in der isolierten Build-Umgebung). Beides betrifft nur die Werkzeugkette, nicht das ausgelieferte Paket.

## Workflows

- **Actions** sind auf vollständige Commit-SHAs festgelegt. Die Version steht als Kommentar dahinter. Ein
  Versionswechsel geschieht bewusst, in einem eigenen Pull Request.
- **Rechte:** Jeder Workflow beginnt mit `contents: read`. Schreibrechte hat nur der Job `publish` in
  `release.yml` (Release, Attestation, Validierungsnachweis).
- **Veröffentlichen** kann nur ein gepushter Tag `v*.*.*` (`github.event_name == 'push'`). Ein Push nach `main`
  startet den Release-Workflow nicht. Ein manueller Lauf veröffentlicht nie, auch wenn er auf einem Tag gestartet
  wird.
- **Testläufe auf festem Commit** („Run workflow“ auf `main` oder einem Tag). Der Lauf prüft genau den Commit, auf
  dem er gestartet wurde. Die Eingabe `sha` (40 Hex-Zeichen) muss diesem Commit entsprechen; ist `main`
  inzwischen weiter, bricht der Lauf ab. Ein über die Eingabe genannter fremder Commit wird nie ausgecheckt, denn
  er liefe sonst als nicht vertrauenswürdiger Code im Cache-Bereich von `main` (CodeQL „Cache Poisoning“):
  - `installer-qa.yml`: Installer-, Update- und Rollback-QA (Eingaben `candidate`/`next` für die Testversionen
    auf dem Runner).
  - `release.yml`: Probelauf bis `publish-plan`.
  - `security.yml`: pip-audit, SBOM, Sicherheitstests. Läuft außerdem wöchentlich und bei Pull Requests, die
    Abhängigkeiten oder Workflows ändern (Dependency Review, bricht ab ab Schweregrad „high“).

  Läufe auf `main` dürfen den Release-Datei-Cache von `main` lesen (Download-Hygiene,
  `docs/DOWNLOAD_STATISTICS.md`).
- **Eingaben** gelangen nur über `env:`/`with:` in Skripte, nie direkt in den Skripttext. Das verhindert
  Script-Injection; ein Test prüft das.

## SBOM, Herkunft und Lizenzen

- **SBOM:** `security.yml` erzeugt eine CycloneDX-1.6-SBOM der Release-Laufzeit
  (`sbom-release-runtime.cdx.json`, Artefakt, 30 Tage). Sie wird nicht automatisch an Releases angehängt. Ob
  die SBOM künftig als Release-Datei erscheint, ist eine Entscheidung des Eigentümers (neue Datei im Release).
- **Herkunft:** Der Release-Workflow erzeugt für veröffentlichte Dateien eine Build-Provenance-Attestation
  (`actions/attest-build-provenance`) und prüft sie mit `gh attestation verify`.
- **Lizenzen:** Die SBOM enthält die Lizenzangaben der Pakete. Das portable Paket legt die Lizenztexte von
  Qt/PySide6, Shiboken, NumPy und defusedxml bei (`tools/build_portable_runtime.py`). Eine automatische
  Positivliste gibt es noch nicht (offener Punkt).

## Stand der Prüfung (08.12.2026)

- pip-audit 2.10.1 meldet für alle drei gesperrten Dateien (Release-Build, Tests 3.11, Tests 3.12): **keine
  bekannten Schwachstellen**.
- GitHub-Einstellungen des Repositorys: Secret Scanning und Push Protection sind an, ebenso Dependabot
  Security Updates. Dependabot legt dafür kurzlebige Zweige `dependabot/**` an. Sie entstehen nur über Pull
  Requests auf `main` und verschwinden mit deren Abschluss.
