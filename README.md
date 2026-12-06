<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/hero-en-dark.png">
  <img alt="ECU Studio AI – Intelligent ECU Calibration. Engineered for Precision." src="docs/brand/hero-en-light.png" width="100%">
</picture>

**English** &nbsp;·&nbsp; [Deutsch](README.de.md)

<br>

**[Download for Windows ›](https://github.com/PCTestAdmin/ECU-Studio-AI/releases/latest)** &nbsp;&nbsp;&nbsp;
[What's new in 1.21.0 ›](docs/RELEASE_NOTES_1.21.0.md) &nbsp;&nbsp;&nbsp;
[Supported ECUs ›](docs/ECU_SUPPORT_MATRIX.md)

<sub>Version 1.21.0 &nbsp;·&nbsp; Windows 10 and 11 &nbsp;·&nbsp; installer or portable ZIP, no Python needed &nbsp;·&nbsp; English and German &nbsp;·&nbsp; GPL-3.0</sub>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/screens/en-dark-workspace.png">
  <img alt="ECU Studio AI workspace: map catalogue with the evidence behind every find, and a heatmap of a detected 16 × 16 map" src="docs/brand/screens/en-light-workspace.png" width="100%">
</picture>

<sub>The real program, recorded on a synthetic demo image. No manufacturer data.</sub>

</div>

<br>

<div align="center">

## Finds calibration maps. Even without a definition.

ECU Studio AI reads the control unit's program code, locates maps, curves and their axes, and tells you<br>
for every single find **which evidence stands behind it**: program code, record structure, or only a data pattern.

</div>

<br>

<table>
<tr>
<td width="33%" valign="top">

### Find
Maps, curves and axes in unknown BIN files: from the addresses the program code loads itself, from records with
counts and axes, and from the structure of the data.

</td>
<td width="33%" valign="top">

### Prove
Every find names its kind of evidence: *code evidence*, *structure evidence* or *data-pattern guess*.
No invented percentages. A find never claims more than it is.

</td>
<td width="33%" valign="top">

### Protect
The original file is never changed. Edits form a traceable layer on top of it, checked by a central write guard,
a flash preflight, a twin-map check and verified checksums.

</td>
</tr>
</table>

<br>

## Evidence, not guesswork

Most tools look for "smooth surfaces". ECU Studio AI first asks: **where does the program code access data, and
with which axes?** Each find is ranked by its strongest kind of evidence. The app shows the kind of evidence,
never a probability.

| Evidence tier | What backs it | What is found |
|---|---|---|
| **Code evidence** | the program code addresses the table, with or without axes | references from C16x, TriCore, 68k, SH-2, HC11 and 8051 code; TriCore calls are experimental |
| **Structure evidence** | record header, axis from a record, axis array | `nx, ny, X axis, Y axis, values`, or a count with rising breakpoints |
| **Data-pattern guess** | row pitch or grid only | a smooth surface without further evidence, kept in a separate, collapsible review group |

<sub>All finds are geometry hypotheses: start, size, data type and axes. Names, units and functions come only from a
matching definition or your own review, never from a guess. The tier is not a probability and is not independently
validated.</sub>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/architecture-en-dark.svg">
  <img alt="How a file moves through ECU Studio AI: load, identify, collect evidence, review, protect and export. Everything runs locally." src="docs/brand/architecture-en-light.svg" width="100%">
</picture>

<br>

## A closer look

<table>
<tr>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/screens/en-dark-3d.png">
  <img alt="3D view of a detected map" src="docs/brand/screens/en-light-3d.png" width="100%">
</picture>
<p align="center"><b>3D view</b><br><sub>Understand a map's shape at a glance, on real or index axes.</sub></p>
</td>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/screens/en-dark-support.png">
  <img alt="Supported ECUs inside the app, with the measured status of each family" src="docs/brand/screens/en-light-support.png" width="100%">
</picture>
<p align="center"><b>Supported ECUs</b><br><sub>Every family with its measured status, right inside the app.</sub></p>
</td>
</tr>
</table>

<details>
<summary><b>More: short clips of the program in action</b></summary>
<br>

| Scan | ORI/MOD comparison | Filter by evidence |
|:---:|:---:|:---:|
| <img src="docs/clips/scan.gif" width="280" alt="Map search with one click"> | <img src="docs/clips/compare.gif" width="280" alt="ORI/MOD comparison"> | <img src="docs/clips/filter.gif" width="280" alt="Filter by evidence tier"> |
| **Software version comparison** | **Map pack** | **XDF export** |
| <img src="docs/clips/versions.gif" width="280" alt="Software version comparison"> | <img src="docs/clips/mappack.gif" width="280" alt="Map pack"> | <img src="docs/clips/xdfexport.gif" width="280" alt="XDF export"> |

<sub>Clips with the German interface, recorded on synthetic demo files from <a href="examples/README.md"><code>examples/demo</code></a>.</sub>

</details>

<br>

## Measured, not promised

The manufacturer definition serves **only as a reference**, never as an input. The results below are those of
1.21.0, measured on the release state and identical to 1.21.0-rc2.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/recall-en-dark.svg">
  <img alt="Exact 2D maps found by ECU Studio AI 1.21.0 per ECU line, calibration area and full flash" src="docs/brand/recall-en-light.svg" width="100%">
</picture>

| Data | Images | Verifiable 2D maps | Found exactly | Data type correct (of exact) |
|---|---:|---:|---:|---:|
| Development data | 58 | 52,508 | 35,276 (67.2%) | 96.2% |
| Holdout, regression only | 105 | 91,370 | 56,688 (62.0%) | 93.1% |

> [!IMPORTANT]
> All values come from **one data provider's private reference data** and are **not independently validated**.
> The holdout has been used as a regression check only since its first measurement. These figures are no promise of
> recognition accuracy, and a recognised map is never a release for flashing. Full tables, method and limits:
> [docs/STABLE_1.21.0.md](docs/STABLE_1.21.0.md#41-ergebnisse-der-erkennungsprüfung-benchmarks) ·
> history per version: [docs/PROGRESS.md](docs/PROGRESS.md).

Synthetic negative controls (random data, erased flash, empty, compressed, repeated data, program code, wrong
family) give no finds; a file of pure ramps gives one.

<br>

## Supported ECUs

Status of the [support matrix](docs/ECU_SUPPORT_MATRIX.md), reviewed for **1.21.0**. A listed family does **not**
mean that its maps are recognised reliably.

| Class | Families | Exact 2D maps (1.21.0) |
|---|---|---|
| **Measured on development data** | Bosch MEVD17.2 (BMW N55) · TriCore | full flash 8,545 / 9,894 · calibration area 4,837 / 9,894 |
| | Bosch MEVD17.2.3 (BMW B38/B48)¹ · TriCore | full flash 17,356 / 23,511 · calibration area 11,874 / 23,511 |
| | Siemens MSD80 (BMW N43/N53/N54)¹ · TriCore | full flash 23,564 / 24,622 · calibration area 11,492 / 27,360 |
| | Siemens MSV90 (BMW N52)¹ · TriCore | full flash 9,727 / 10,722 · calibration area 4,156 / 13,340 |
| | Bosch ME9 (BMW N40)¹ · PowerPC | calibration area 413 / 1,024 |
| | Siemens MS43 · C167 | 197 / 367, precision 78% (community XDF) |
| **Regression** | Siemens MS42 · C167 | 22 / 213, precision 71%; recognition is low |
| **Historically measured** | Bosch EDC17CP09, EDC16C31/C35, ME9.2.1, MED9.1, MED17.1.62, ME7/ME7.5, M4.4 · Siemens MSD85, MS45 · BMW MSS54 · Denso SH-2 (Subaru) · GM P01 · Hyundai/Kia SIM2K · Speeduino | measured 21 Oct 2026 (1.15/1.16); reference pairs no longer available, not repeated |
| **Identification only** | further Bosch EDC17, EDC16C34, MED17.5/17.7, MEVD17.4.6, MG1, MD1 · Continental Simos, SID · Siemens MSD81/MSV70/MSV80 | family can be named from identifiers; recognition **not measured** |
| **Not tested** | Delco Multec S ("D98…") · Siemens MSS60 | no legally usable reference pairs |

<sub>¹ Partly holdout of one data provider, used as regression only. Nothing here is independently validated. Private
references; only counts are published. In the app: <b>Help → Supported ECUs …</b></sub>

> Do you have an original with a matching definition you are allowed to use? Such measurements move the project
> forward most. See [CONTRIBUTING.md](CONTRIBUTING.md). Please **never upload original firmware**.

<br>

## Everything in one workbench

<table>
<tr>
<td width="33%" valign="top">

**Recognise**
- Maps without a definition, from code references, records with axes and data patterns
- Axes detected, assigned and shown as shared axis groups
- Evidence tier for every find
- Duplicates and monitoring copies marked
- Software version comparison with name transfer
- Function graph (experimental, off by default) and signal tracing

</td>
<td width="33%" valign="top">

**Verify**
- Flash preflight for every changed byte
- Twin maps checked for the same change
- Checksums and integrity: five clear states, correction only where the method is proven on the original, with byte preview and re-check ([details](docs/CHECKSUMMEN.md))
- Software ID (EPK) checked against the definition

</td>
<td width="33%" valign="top">

**Edit**
- Definitions: XDF, A2L/DAMOS, RomRaider, CSV, HEX/S19, [map packs](docs/MAP_PACK.md)
- Views: table, heatmap, 2D, 3D, hex editor, memory atlas
- Cell-accurate ORI/MOD comparison
- Definition editor with preview, XDF export with re-import check
- Undo/redo, project states, batch with preview

</td>
</tr>
</table>

<br>

## Get ECU Studio AI

| | Installer | Portable |
|---|---|---|
| **File** | `ECU-Studio-AI-<version>-setup.exe` | `ECU-Studio-AI-<version>-windows-x64.zip` |
| **Setup** | no administrator rights needed | unpack and start `ECU-Studio-AI.exe` |
| **Updates** | from the app, with checksum, self-test and rollback | the same |

**[Get the latest version ›](https://github.com/PCTestAdmin/ECU-Studio-AI/releases/latest)** &nbsp;
Then **File → Open BIN …**. A synthetic demo file to try it out is in [`examples/demo`](examples/README.md).
The language is under *Settings → Sprache / Language*; it follows the system language by default.

<details>
<summary><b>Windows says "Windows protected your PC"?</b></summary>
<br>

ECU Studio AI is **not code-signed** yet, so Windows SmartScreen warns on the first start. Choose **More info →
Run anyway**, or before unpacking: right-click the ZIP → **Properties** → tick **Unblock** → OK.

Check authenticity: the SHA-256 of the file (`Get-FileHash <file>`) must match the release's `.sha256` file, and
`gh attestation verify <file> --repo PCTestAdmin/ECU-Studio-AI` proves the build origin.
</details>

<details>
<summary><b>How do updates work?</b></summary>
<br>

| Step | What happens |
|---|---|
| Check | Only when you want: **Settings → Check for updates now**, or at start and at most once a day once you switch on **Check for updates automatically** (off by default). Only the GitHub Releases API is asked, only for **stable** versions; nothing is uploaded. Without internet nothing happens. Release candidates are offered only after you switch on the test channel. |
| Ask | Version and changes: **Update now** · **Remind me later** · **Skip this version**. |
| Fetch | Only from this repository's releases; the SHA-256 must match the published checksum **and** GitHub's own value. |
| Install | After closing (unsaved work is asked for) by a separate updater: every file checked, your own files kept, the old version backed up. |
| Safeguard | Self-test of the new version, automatic return to the old one on failure. **Settings → Restore previous version …** brings it back at any time. |

Projects and settings live outside the program folder and stay untouched. Unsaved work is saved every two minutes as
a recovery project in `%USERPROFILE%\.ecu_studio_ai\recovery`. Before every release this exact path is played
through automatically on fresh Windows Server 2022 and 2025 machines.
</details>

<br>

## Safety and limits

> [!WARNING]
> **ECU Studio AI never grants a release for flashing.** Checksums are verified and corrected only with a method
> proven on the original or a verified profile; signatures and other checks of the control unit remain unchecked.
> Check modified files with a suitable tool before flashing. Changes can affect type approval, emissions and
> insurance cover.

| ECU Studio AI does | ECU Studio AI deliberately does **not** |
|---|---|
| keep the original unchanged and record changes as a traceable layer | automatic "stage 1" tuning |
| show every find with its kind of evidence | disable emission or protection functions |
| correct checksums only with a proven method, with preview, re-check and log | grant flash releases or bypass signatures |
| keep firmware on your PC; it is never uploaded | invent map names |

No firmware in the repository: tests block program files, archives and firmware outside `examples/`. Bundled MS4x
XDFs (MS4x Dev Team) and rusEFI presets are GPL-3.0, with their origin in the `NOTICE.txt` files under
`src/ecu_studio/recognition/data/`. Please report vulnerabilities confidentially: [SECURITY.md](SECURITY.md).

<br>

## For developers

```bat
start_windows.bat          :: create the environment and start the app (Python 3.10–3.13)
python -m pytest -q        :: all tests
build_exe_windows.bat      :: build the Windows package (ZIP + installer, with tests)
```

[Documentation](docs/README.md) · [Release process](docs/RELEASE.md) · [Examples](examples/README.md) ·
[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Roadmap](ROADMAP.md)

<a href="ROADMAP.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/roadmap-dark.svg">
  <img alt="Roadmap: 1.21.0 released (stable), 1.22.0 planned" src="docs/images/roadmap-light.svg" width="100%">
</picture></a>

<br>

<div align="center">
<sub>ECU Studio AI · <a href="LICENSE">GPL-3.0</a> · a calibration tool without manufacturer affiliation, no substitute for an expert review</sub>
</div>
