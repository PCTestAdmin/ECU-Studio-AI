# ECU-/TCU-Unterstützung – Matrix (erzeugt)

Erzeugt mit `python -m ecu_studio.tools.support_matrix build` aus `recognition/data/support/` – **nicht von Hand bearbeiten**. Geprüft für Version **1.21.0** am 2026-11-29.

Messwerte: aktuelle Messungen mit der Erkennung von v1.21.0-rc2 (Commit edd926c, Erkennung byte-identisch zu 0df29ee) bzw. direkt mit 0df29ee; ältere Werte als historisch markiert. Private Referenzen bleiben lokal, veröffentlicht werden nur Zählwerte. Prozessorangaben mit Quelle; Drittquellen sind gekennzeichnet.

Eine aufgeführte Familie heißt **nicht**, dass ihre Kennfelder zuverlässig erkannt werden. Eine gemessene Kennfelderkennung ist keine vollständige Steuergeräte-Unterstützung und **keine Flashfreigabe**. Fehlende Messwerte stehen als „–“, nie als 0 %.

## Status

| Zeichen | Status | Bedeutung |
|---|---|---|
| ✅ | Unabhängig validiert | An Daten gemessen, an denen nichts entwickelt, trainiert oder eingestellt wurde. |
| 🔵 | Auf Entwicklungsdaten gemessen | Mit echter Firmware und Referenz gemessen; die Regeln wurden an diesen oder verwandten Daten entwickelt (Holdout nur als Regression). |
| 🟡 | Teilweise unterstützt | Einzelne Teile funktionieren nachweislich, andere nicht oder nur mit Definition. |
| 🧪 | Experimentell | Läuft, aber nicht ausreichend gegen Referenzen geprüft. |
| 🕓 | Historisch gemessen | Messung mit einer älteren Programmversion; mit der aktuellen nicht wiederholt. |
| 🏷️ | Identifikation vorhanden | Die Familie kann aus Kennungen in der Datei benannt werden; keine Messung der Erkennung. |
| ⚪ | Nicht getestet | Keine Firmware/Referenz-Paare vorhanden; Qualität unbekannt. |
| ⛔ | Nicht unterstützt | Die Funktion gibt es für diese Familie nicht. |

## Übersicht

| Art | Unabhängig validiert | Auf Entwicklungsdaten gemessen | Teilweise unterstützt | Experimentell | Historisch gemessen | Identifikation vorhanden | Nicht getestet | Nicht unterstützt | gesamt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ECU | 0 | 7 | 0 | 0 | 16 | 11 | 2 | 0 | 36 |
| TCU | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Motorsteuergeräte (ECU)

| Steuergerät | Hersteller | Architektur | Status | 2D | 1D | Achsen | Code | Funktion | Ident. | Definition | CS prüfen | CS korr. | Messung |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BMW MSS54 | BMW | Motorola CPU32 | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | 🕓 | ⚪ | ⛔ | 🕓 | ⛔ | ⛔ | nur historisch |
| Bosch EDC16C31 | Bosch | PowerPC (MPC5xx) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | ⛔ | ⚪ | 🕓 | 🕓 | 🧪 | ⛔ | nur historisch |
| Bosch EDC16C34 / EDC16CP34 | Bosch | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16C35 | Bosch | PowerPC (NXP/ST) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | ⛔ | ⚪ | 🕓 | 🕓 | 🧪 | ⛔ | nur historisch |
| Bosch EDC17C46 / C64 / C74 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17CP02 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17CP09 | Bosch | Infineon TriCore (AUDO) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | 🕓 | ⚪ | 🕓 | 🕓 | 🧪 | ⛔ | nur historisch |
| Bosch EDC17CP14 / CP20 / CP44 / CP45 / CP46 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch M4.4 | Bosch | 8051 | 🕓 Historisch gemessen | 🕓 | 🕓 | ⚪ | 🕓 | ⚪ | 🕓 | 🕓 | ⛔ | ⛔ | nur historisch |
| Bosch MD1 (MD1CS001, MD1CS004, MD1CP002) | Bosch | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / PowerPC (NXP/ST)) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch ME7 (Volvo) | Bosch | C16x/ST10 | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | 🕓 | ⚪ | 🕓 | 🕓 | 🔵 | 🟡 | nur historisch |
| Bosch ME7.5 | Bosch | C16x/ST10 | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | 🕓 | ⚪ | 🕓 | 🕓 | 🔵 | 🟡 | nur historisch |
| Bosch ME9 | Bosch | PowerPC | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | 🔵 | ⛔ | ⚪ | 🟡 | 🔵 | ✅ | 🟡 | 2026-11-26, 1.21.0-rc2 |
| Bosch ME9.2.1 | Bosch | PowerPC | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | ⛔ | ⚪ | 🕓 | 🕓 | ✅ | 🟡 | nur historisch |
| Bosch MED17.1.62 | Bosch | Infineon TriCore (AUDO) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | 🕓 | ⚪ | 🕓 | 🕓 | 🧪 | ⛔ | nur historisch |
| Bosch MED17.5 / 17.5.5 / 17.5.25 / 17.7 / 17.7.2 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED9.1 | Bosch | PowerPC (NXP/ST) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | ⛔ | ⚪ | 🕓 | 🕓 | ✅ | 🟡 | nur historisch |
| Bosch MEVD17.2 | Bosch | Infineon TriCore (AUDO) | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | 🔵 | 🧪 | 🧪 | 🟡 | 🔵 | 🧪 | ⛔ | 2026-11-26, 1.21.0-rc2 |
| Bosch MEVD17.2.3 | Bosch | Infineon TriCore (AUDO) | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | 🔵 | 🧪 | ⚪ | 🟡 | 🔵 | 🧪 | ⛔ | 2026-11-26, 1.21.0-rc2 |
| Bosch MEVD17.4.6 | Bosch | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MG1 (MG1CS001, MG1CS002, MG1CS011, MG1CS201) | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Delphi/Delco Multec S („D98…“) | Delphi/Delco | Motorola HC12 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Denso SH-2 (Subaru 5EAT) | Denso | Renesas SuperH | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | ⛔ | ⚪ | 🕓 | 🕓 | ⛔ | ⛔ | nur historisch |
| GM P01 | GM/Delco | Motorola 68k | 🕓 Historisch gemessen | 🕓 | 🕓 | ⚪ | 🕓 | ⚪ | 🕓 | 🕓 | ⛔ | ⛔ | nur historisch |
| Hyundai/Kia SIM2K (Hyundai N) | Hyundai Kefico | Infineon TriCore | 🕓 Historisch gemessen | 🕓 | 🕓 | ⚪ | 🕓 | ⚪ | ⛔ | 🕓 | ⛔ | ⛔ | nur historisch |
| Continental SID208 / SID807 / SID807EVO / SID310 / SID321 | Siemens/Continental | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / Infineon TriCore (AUDO) / PowerPC (NXP/ST)) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Continental Simos 8 / 10 / 12 / 18.1 / 18.2 / 18.10 / 19 | Siemens/Continental | Infineon TriCore | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens MS42 | Siemens/Continental | C16x/ST10 | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | ⚪ | 🔵 | ⚪ | 🔵 | 🔵 | ⛔ | ⛔ | 2026-11-29, 1.21.0-rc2 |
| Siemens MS43 | Siemens/Continental | C16x/ST10 | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | 🔵 | 🔵 | ⚪ | 🔵 | 🔵 | ⛔ | ⛔ | 2026-11-29, 1.21.0-rc2 |
| Siemens MS45 | Siemens/Continental | PowerPC (NXP/ST) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | ⛔ | ⚪ | 🕓 | 🕓 | ⛔ | ⛔ | nur historisch |
| Siemens MSD80 | Siemens/Continental | Infineon TriCore (AUDO) | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | 🔵 | 🧪 | 🧪 | 🟡 | 🔵 | ⛔ | ⛔ | 2026-11-29, 1.21.0-rc2 |
| Siemens MSD81 / MSV70 / MSV80 | Siemens/Continental | uneinheitlich in der Drittquelle (Infineon TriCore (AUDO) / PowerPC (NXP/ST)) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens MSD85 | Siemens/Continental | Infineon TriCore (AUDO) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | 🕓 | ⚪ | 🕓 | 🕓 | ⛔ | ⛔ | nur historisch |
| Siemens MSS60 | Siemens/Continental | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Siemens MSV90 | Siemens/Continental | Infineon TriCore (AUDO) | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | 🔵 | 🧪 | ⚪ | 🟡 | 🔵 | ⛔ | ⛔ | 2026-11-26, 1.21.0-rc2 |
| Speeduino (Open Source, TunerStudio) | Speeduino (Open Source) | AVR / ARM | 🕓 Historisch gemessen | 🕓 | 🕓 | ⚪ | ⛔ | ⚪ | ⛔ | 🕓 | ⛔ | ⛔ | nur historisch |

## Messungen (aktuell)

| Steuergerät | Messung | Version / Commit | Datum | Datenrolle | Abbild | Abbilder | Softwarestände | Referenz | Verfahren | 2D exakt | 2D exakt ab 4 × 4 | Kennlinien exakt | Achsen (1D) exakt | Achsen an 2D richtig | Datentyp richtig | Präzision 2D | Laufzeit s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bosch ME9 | ME9-N40 (Kalibrierbereich) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Holdout (nur Regression) | Kalibrierbereich | 3 | 3 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 413 / 1 024 (40,3%) | 413 / 991 | 297 / 1 750 | 1 089 / 2 628 | 375 / 375 | 93,5% | – (Referenz unvollständig) | 5.0–5.3 |
| Bosch MEVD17.2 | MEVD17.2-N55 (Kalibrierbereich) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Entwicklungsdaten | Kalibrierbereich | 9 | 9 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 4 837 / 9 894 (48,9%) | 4 837 / 9 448 | 4 128 / 13 902 | 14 621 / 32 497 | 4 756 / 4 756 | 93,2% | – (Referenz unvollständig) | 5.4–9.0 |
| Bosch MEVD17.2 | MEVD17.2-N55 (Vollflash) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Entwicklungsdaten | Vollflash | 9 | 9 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 8 545 / 9 894 (86,4%) | 6 915 / 9 448 | 7 274 / 13 902 | 24 806 / 32 497 | 8 466 / 8 466 | 97,2% | – (Referenz unvollständig) | 13.3–16.2 |
| Bosch MEVD17.2.3 | MEVD17.2.3-B38 (Kalibrierbereich) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Holdout (nur Regression) | Kalibrierbereich | 11 | 11 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 6 005 / 11 780 (51,0%) | 5 994 / 11 042 | 7 365 / 20 074 | 20 250 / 41 896 | 5 961 / 5 970 | 92,6% | – (Referenz unvollständig) | 5.8–7.1 |
| Bosch MEVD17.2.3 | MEVD17.2.3-B38 (Vollflash) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Holdout (nur Regression) | Vollflash | 11 | 11 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 8 783 / 11 780 (74,6%) | 7 892 / 11 042 | 9 396 / 20 074 | 27 443 / 41 896 | 8 738 / 8 747 | 95,0% | – (Referenz unvollständig) | 21.8–23.5 |
| Bosch MEVD17.2.3 | MEVD17.2.3-B38I12 (Kalibrierbereich) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Holdout (nur Regression) | Kalibrierbereich | 4 | 4 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 1 518 / 3 099 (49,0%) | 1 518 / 2 840 | 2 245 / 6 070 | 5 547 / 11 340 | 1 505 / 1 505 | 91,6% | – (Referenz unvollständig) | 5.2–5.8 |
| Bosch MEVD17.2.3 | MEVD17.2.3-B38I12 (Vollflash) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Holdout (nur Regression) | Vollflash | 4 | 4 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 2 233 / 3 099 (72,1%) | 1 976 / 2 840 | 2 365 / 6 070 | 6 963 / 11 340 | 2 217 / 2 217 | 95,2% | – (Referenz unvollständig) | 20.4–21.1 |
| Bosch MEVD17.2.3 | MEVD17.2.3-B48 (Kalibrierbereich) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Holdout (nur Regression) | Kalibrierbereich | 8 | 8 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 4 351 / 8 632 (50,4%) | 4 343 / 8 168 | 5 346 / 14 616 | 14 698 / 30 432 | 4 312 / 4 320 | 92,8% | – (Referenz unvollständig) | 5.8–6.5 |
| Bosch MEVD17.2.3 | MEVD17.2.3-B48 (Vollflash) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Holdout (nur Regression) | Vollflash | 8 | 8 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 6 340 / 8 632 (73,4%) | 5 720 / 8 168 | 8 307 / 14 616 | 21 429 / 30 432 | 6 304 / 6 312 | 95,0% | – (Referenz unvollständig) | 21.5–24.4 |
| Siemens MS42 | MS42-0110C6 | 1.21.0-rc2 / `0df29ee` | 2026-11-29 | Regression | Vollflash | 1 | 1 | vollständige Definition | 2D ab 4 × 4, Start/Größe/Zellbreite gleich | 22 / 213 (10,3%) | 22 / 213 | – / – | – / – | 0 / 0 | 100,0% | 70,8% | 2.08 |
| Siemens MS43 | MS43-430069 | 1.21.0-rc2 / `0df29ee` | 2026-11-29 | Entwicklungsdaten | Vollflash | 1 | 1 | vollständige Definition | 2D ab 4 × 4, Start/Größe/Zellbreite gleich | 197 / 367 (53,7%) | 197 / 367 | – / – | – / – | 175 / 178 | 93,4% | 77,9% | 3.82 |
| Siemens MSD80 | MSD80-I8A0S | 1.21.0-rc2 / `0df29ee` | 2026-11-29 | Entwicklungsdaten | Vollflash | 1 | 1 | Teil-Definition | 2D ab 4 × 4, Start/Größe/Zellbreite gleich | 93 / 99 (93,9%) | 93 / 99 | – / – | – / – | 86 / 93 | 100,0% | – (Referenz unvollständig) | 12.64 |
| Siemens MSD80 | MSD80-N53/N54 (Kalibrierbereich) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Entwicklungsdaten | Kalibrierbereich | 21 | 19 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 7 091 / 17 107 (41,5%) | 7 056 / 16 464 | 5 370 / 35 880 | 21 516 / 57 240 | 6 837 / 6 855 | 89,7% | – (Referenz unvollständig) | 6.5–13.0 |
| Siemens MSD80 | MSD80-N53/N54 (Vollflash) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Entwicklungsdaten | Vollflash | 19 | 19 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 14 803 / 15 613 (94,8%) | 13 215 / 15 028 | 12 211 / 33 196 | 35 902 / 53 164 | 14 682 / 14 713 | 99,7% | – (Referenz unvollständig) | 11.1–20.6 |
| Siemens MSD80 | MSD80-N43 (Kalibrierbereich) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Holdout (nur Regression) | Kalibrierbereich | 11 | 10 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 4 401 / 10 253 (42,9%) | 4 379 / 9 890 | 3 161 / 20 194 | 12 700 / 34 534 | 4 275 / 4 287 | 88,4% | – (Referenz unvollständig) | 10.8–13.3 |
| Siemens MSD80 | MSD80-N43 (Vollflash) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Holdout (nur Regression) | Vollflash | 10 | 10 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 8 761 / 9 009 (97,2%) | 7 923 / 8 693 | 7 059 / 18 363 | 21 038 / 31 401 | 8 711 / 8 733 | 99,8% | – (Referenz unvollständig) | 10.9–12.7 |
| Siemens MSV90 | MSV90-N52 (Kalibrierbereich) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Holdout (nur Regression) | Kalibrierbereich | 19 | 16 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 4 156 / 13 340 (31,2%) | 4 140 / 12 498 | 630 / 38 429 | 8 876 / 40 603 | 3 801 / 3 813 | 68,1% | – (Referenz unvollständig) | 7.6–9.3 |
| Siemens MSV90 | MSV90-N52 (Vollflash) | 1.21.0-rc2 / `edd926c4c` | 2026-11-26 | Holdout (nur Regression) | Vollflash | 16 | 16 | Hersteller-A2L (privat, lokal; nur Zählwerte) | 2D ab 2 × 2 (zusätzlich ab 4 × 4 ausgewiesen), Hersteller-A2L, EPK-Prüfung | 9 727 / 10 722 (90,7%) | 8 406 / 10 033 | 8 925 / 32 360 | 23 071 / 34 196 | 9 690 / 9 690 | 97,4% | – (Referenz unvollständig) | 15.2–16.6 |

## Messungen (historisch, nicht mit der aktuellen Version wiederholt)

| Steuergerät | Messung | Version | Datum | Datenrolle | Referenz | 2D exakt (ab 4 × 4) | Präzision 2D | exakt 1D |
|---|---|---|---|---|---|---|---|---|
| BMW MSS54 | MSS54 211322001501J424 | 1.15.0 | 2026-10-21 | Training (historisch) | vollständige Referenz | 97 / 128 | 72,9% | 0 |
| Bosch EDC16C31 | EDC16C31 6m661411 | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz (lokal nicht mehr vorhanden) | 272 / 364 | 81,9% | 943 |
| Bosch EDC16C35 | EDC16C35 4M702389 | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz (lokal nicht mehr vorhanden) | 283 / 387 | 81,1% | 942 |
| Bosch EDC17CP09 | EDC17CP09 6P8KB574 | 1.15.0 | 2026-10-21 | Entwicklungsdaten | vollständige Referenz (lokal nicht mehr vorhanden) | 463 / 703 | 84,9% | 1 668 |
| Bosch M4.4 | Volvo M4.4 | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 8 / 28 | – | 0 |
| Bosch ME7 (Volvo) | ME7 40LNHJ | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 11 / 48 | – | 8 |
| Bosch ME7 (Volvo) | ME7 50GMHJ | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 7 / 38 | – | 0 |
| Bosch ME7.5 | ME7.5 06A906032HS | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 85 / 266 | – | 134 |
| Bosch ME7.5 | ME7.5 8E0909518AK | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 43 / 129 | – | 45 |
| Bosch ME9 | ME9 770115XE | 1.15.0 | 2026-10-21 | Entwicklungsdaten | vollständige Referenz | 98 / 233 | 61,8% | 271 |
| Bosch ME9.2.1 | ME9.2.1 725D601B | 1.15.0 | 2026-10-21 | Entwicklungsdaten | vollständige Referenz | 170 / 460 | 72,4% | 597 |
| Bosch MED17.1.62 | MED17.1.62 404A | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 134 / 1 337 | – | 231 |
| Bosch MED17.1.62 | MED17.1.62 404E | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 136 / 1 337 | – | 232 |
| Bosch MED17.1.62 | MED17.1.62 404G | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 133 / 1 337 | – | 232 |
| Bosch MED17.1.62 | MED17.1.62 404H | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 145 / 1 223 | – | 232 |
| Bosch MED17.1.62 | MED17.1.62 404J | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 128 / 1 323 | – | 229 |
| Bosch MED17.1.62 | MED17.1.62 404L | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 121 / 1 137 | – | 212 |
| Bosch MED9.1 | MED9 1K090711S | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | Teil-Referenz | 11 / 43 | – | 1 |
| Denso SH-2 (Subaru 5EAT) | Subaru 5AT_3.272_LEGAS_EJDM20 | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 147 / 147 | – | 0 |
| Denso SH-2 (Subaru 5EAT) | Subaru 5AT_3.583_LEGASE_JDM20 | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 147 / 147 | – | 0 |
| Denso SH-2 (Subaru 5EAT) | Subaru 8EFB206000_08FB2WA0_14 | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 178 / 192 | – | 0 |
| GM P01 | GM P01 | 1.15.0 | 2026-10-21 | Entwicklungsdaten | Teil-Referenz | 10 / 43 | – | 21 |
| Hyundai/Kia SIM2K (Hyundai N) | SIM2K CNNKKM___TAA | 1.15.0 | 2026-10-21 | Training (historisch) | vollständige Referenz | 9 / 524 | 15,3% | 0 |
| Hyundai/Kia SIM2K (Hyundai N) | SIM2K JSNNJMK__S2A | 1.15.0 | 2026-10-21 | Training (historisch) | vollständige Referenz | 15 / 555 | 17,6% | 0 |
| Siemens MS42 | MS42 0110C6 | 1.15.0 | 2026-10-21 | Training (historisch) | vollständige Referenz | 22 / 213 | 72,0% | 398 |
| Siemens MS43 | MS43 430069 | 1.15.0 | 2026-10-21 | Training (historisch) | vollständige Referenz | 197 / 379 | 79,4% | 743 |
| Siemens MS45 | MS45 4520D30S | 1.15.0 | 2026-10-21 | Entwicklungsdaten | vollständige Referenz | 30 / 472 | 66,1% | 204 |
| Siemens MSD80 | MSD80 37IIAFAA | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz (lokal nicht mehr vorhanden) | 217 / 864 | 81,8% | 839 |
| Siemens MSD80 | MSD80 37IIAGAA | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz (lokal nicht mehr vorhanden) | 219 / 864 | 82,3% | 852 |
| Siemens MSD80 | MSD80 37IIAKAA | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz (lokal nicht mehr vorhanden) | 219 / 864 | 81,6% | 851 |
| Siemens MSD80 | MSD80 37IIALAA | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz (lokal nicht mehr vorhanden) | 223 / 864 | 82,4% | 863 |
| Siemens MSD80 | MSD80 37IIAMAA | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz (lokal nicht mehr vorhanden) | 220 / 864 | 81,4% | 853 |
| Siemens MSD80 | MSD80 37IIANAA | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz (lokal nicht mehr vorhanden) | 224 / 864 | 81,7% | 865 |
| Siemens MSD85 | MSD85 791I200S | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz (lokal nicht mehr vorhanden) | 279 / 1 026 | 81,2% | 1 128 |
| Speeduino (Open Source, TunerStudio) | Speeduino M43_PnP | 1.15.0 | 2026-10-21 | Entwicklungsdaten | vollständige Referenz | 2 / 20 | 71,4% | 0 |
| Speeduino (Open Source, TunerStudio) | Speeduino M50NV_PnP | 1.15.0 | 2026-10-21 | Entwicklungsdaten | vollständige Referenz | 2 / 20 | 62,5% | 0 |
| Speeduino (Open Source, TunerStudio) | Speeduino M50TU_PnP | 1.15.0 | 2026-10-21 | Entwicklungsdaten | vollständige Referenz | 2 / 20 | 62,5% | 0 |
| Speeduino (Open Source, TunerStudio) | Speeduino M52TU_PnP | 1.15.0 | 2026-10-21 | Entwicklungsdaten | vollständige Referenz | 2 / 20 | 63,6% | 0 |
| Speeduino (Open Source, TunerStudio) | Speeduino M52_PnP | 1.15.0 | 2026-10-21 | Entwicklungsdaten | vollständige Referenz | 2 / 20 | 71,4% | 0 |
| Speeduino (Open Source, TunerStudio) | Speeduino M60_PnP | 1.15.0 | 2026-10-21 | Entwicklungsdaten | vollständige Referenz | 1 / 20 | 66,7% | 0 |
| Speeduino (Open Source, TunerStudio) | Speeduino 4g93_stock | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz | 0 / 18 | 55,6% | 0 |
| Speeduino (Open Source, TunerStudio) | Speeduino Audi_A4_B5_1.8t | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz | 1 / 20 | 45,5% | 0 |
| Speeduino (Open Source, TunerStudio) | Speeduino Miata_PNP96-98_SpeedyEFI | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz | 1 / 18 | 44,4% | 0 |
| Speeduino (Open Source, TunerStudio) | Speeduino Miata_PNP99-00_SpeedyEFI | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz | 1 / 20 | 54,5% | 0 |
| Speeduino (Open Source, TunerStudio) | Speeduino NA6_PNP_base_tune | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz | 1 / 20 | 40,0% | 0 |
| Speeduino (Open Source, TunerStudio) | Speeduino NA8_PNP_base_tune | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz | 1 / 20 | 50,0% | 0 |
| Speeduino (Open Source, TunerStudio) | Speeduino NB8B_PNP_base_tune | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz | 0 / 19 | 75,0% | 0 |
| Speeduino (Open Source, TunerStudio) | Speeduino Speeduino_base_tune | 1.15.0 | 2026-10-21 | Test (nie eingestellt) | vollständige Referenz | 1 / 20 | 50,0% | 0 |

## Grenzen, benötigte Daten, Fahrzeuge und Quellen

**BMW MSS54**

- Grenzen: Community-XDF; zur Konfidenz-Kalibrierung verwendet.
- Steuergeräteidentifikation: Kein Muster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden; nur in der Messung vom 21.10.2026 enthalten.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Bosch EDC16C31**

- Grenzen: Historische Messung vom 21.10.2026 mit Hersteller-A2L, die lokal nicht mehr vorliegt: am 01.11.2026 nicht wiederholbar. Ein Softwarestand. Datei nennt C31 und C35 – Familie per Kennung mehrdeutig. Drittquelle nennt zusätzlich TC299, TC389 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Steuergeräteidentifikation: Mehrdeutig: Datei nennt C31 und C35 (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.

**Bosch EDC16C34 / EDC16CP34**

- Grenzen: Drittquelle nennt zusätzlich C167 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Original-BIN + A2L
- Mikrocontroller: MPC562, MPC564 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16C35**

- Grenzen: Historische Messung vom 21.10.2026 mit Hersteller-A2L, die lokal nicht mehr vorliegt: am 01.11.2026 nicht wiederholbar. Ein Softwarestand. Datei nennt C31 und C35 – Familie per Kennung mehrdeutig.
- Mikrocontroller: MPC562, MPC564 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Mehrdeutig: Datei nennt C31 und C35 (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C46 / C64 / C74**

- Benötigt: Original-BIN + passende A2L, je 2 Softwarestände
- Mikrocontroller: TC1767, TC1797, TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17CP02**

- Grenzen: Nur A2L vorhanden (4P1C2558), keine Firmware. Drittquelle nennt zusätzlich SH7254x (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Firmware zum Softwarestand 4P1C2558
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17CP09**

- Grenzen: Historische Messung vom 21.10.2026 mit Hersteller-A2L, die lokal nicht mehr vorliegt: am 01.11.2026 nicht wiederholbar. Ein Softwarestand (BMW). Gruppenkennfelder mit gemeinsamen Achsen (MapG) werden kaum erkannt; TriCore-Code-Verweise auf Kennfelder ließen sich nicht nutzen (Zugriff nicht über movh.a/lea).
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Familie aus EPK richtig (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden; nur in der Messung vom 21.10.2026 enthalten.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17CP14 / CP20 / CP44 / CP45 / CP46**

- Benötigt: Original-BIN (vollständiger Flash) + passende Hersteller-A2L mit EPK, je 2 Softwarestände
- Mikrocontroller: TC1796, TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch M4.4**

- Grenzen: Teil-XDF.
- Steuergeräteidentifikation: Familie aus EPK richtig (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden; nur in der Messung vom 21.10.2026 enthalten.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Bosch MD1 (MD1CS001, MD1CS004, MD1CP002)**

- Benötigt: Original-BIN + passende A2L (DAMOS) mit EPK
- Mikrocontroller: SPC5777M, TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME7 (Volvo)**

- Grenzen: Community-XDFs (Teilreferenz).
- Steuergeräteidentifikation: Familie aus EPK richtig, 2 Dateien (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden; nur in der Messung vom 21.10.2026 enthalten.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Multipoint unabhängig belegt; zusätzlich ROMSYS, CRC-Tabelle, Hauptdaten-Prüfsumme, Hauptprogramm am Original ME7.5 gemessen (8/8). Hauptdaten-CRC32 nicht unterstützt.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau.

**Bosch ME7.5**

- Grenzen: Community-XDFs (Teilreferenz).
- Mikrocontroller: MPC562, TC1724 (eigene Analyse (Programmcode dieser Familie dekodiert))
- Steuergeräteidentifikation: Familie aus EPK richtig, 2 Dateien (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden; nur in der Messung vom 21.10.2026 enthalten.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Multipoint unabhängig belegt; zusätzlich ROMSYS, CRC-Tabelle, Hauptdaten-Prüfsumme, Hauptprogramm am Original ME7.5 gemessen (8/8). Hauptdaten-CRC32 nicht unterstützt.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME9**

- Grenzen: N40-Kalibrierbereiche (Holdout, nur Regression); die Messung ME9 770115XE vom 21.10.2026 ist historisch.
- Fahrzeug: BMW – Motor N40 (eigene Messdaten: A2L-Projekte des privaten Messbestands (nur Linie))
- Steuergeräteidentifikation: ME9-N40-Kalibrierbereiche: 0 von 3 aus der Datei bestimmbar (Messung rc2).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Bosch-Multipoint-Tabellen: 199/199 Herstellerwerte in drei Originalen (ME7.x, ME9, MED9); deckt nur die Tabellen ab.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau.

**Bosch ME9.2.1**

- Grenzen: Ein Softwarestand; keine Kennung in der Datei.
- Steuergeräteidentifikation: Keine Kennung in der Datei (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Bosch-Multipoint-Tabellen: 199/199 Herstellerwerte in drei Originalen (ME7.x, ME9, MED9); deckt nur die Tabellen ab.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau.

**Bosch MED17.1.62**

- Grenzen: Nur Kalibrierbereich (496 KB) mit Teil-XDF: Präzision nicht messbar.
- Benötigt: Hersteller-A2L zu einem der Stände
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Nur Teilenummer, keine Familie (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden; nur in der Messung vom 21.10.2026 enthalten.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.5 / 17.5.5 / 17.5.25 / 17.7 / 17.7.2**

- Benötigt: Original-BIN + passende A2L
- Mikrocontroller: TC1766, TC1767, TC1782, TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED9.1**

- Grenzen: Teil-XDF mit 43 Kennfeldern.
- Benötigt: vollständige A2L
- Mikrocontroller: MPC562 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Familie aus EPK richtig (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Bosch-Multipoint-Tabellen: 199/199 Herstellerwerte in drei Originalen (ME7.x, ME9, MED9); deckt nur die Tabellen ab.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.2**

- Grenzen: Nur BMW-N55-Stände eines Datengebers (Entwicklungsdaten). Präzision nicht ausweisbar (A2L beschreibt nicht jede Tabelle). TriCore-Codeerkennung experimentell.
- Fahrzeug: BMW – Motor N55 (Herstellerunterlage: BMW-Schulungsunterlage N55 (DME MEVD17.2), https://manualslib.com/manual/1590417/Bmw-N55.html?page=87)
- Fahrzeug: BMW – Motor N55 (eigene Messdaten: A2L-Projekte des privaten Messbestands (nur Linie))
- Steuergeräteidentifikation: 18 von 18 Abbildern (9 Vollflash, 9 Kalibrierbereiche) über die Bosch-EPK benannt: 14 × MEVD17.2, 4 × nur Plattform MED17 (Messung rc2).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: TriCore-Codebelege (Interpolationsaufrufe, Direktladen, Zeigertripel): Entwicklungsdaten MEVD17.2/MSD80. Funde der in 1.21.0 neuen Codebelege (Kennlinienroutinen, nur im Code erkennbare Achsen) sind einzeln als experimentell gekennzeichnet.
- Funktionsidentifikation: QP6: ohne Definition keine Namen; mit Teil-Definition bei bekannten Funktionen hohe Präzision, bei unbekannten nur falsche Namen (verdeckte Funktionen 50 %: 520 falsch). In 1.21.0 ab Werk aus; einschaltbar unter Werkzeuge → Funktionshypothesen anzeigen (experimentell).
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.

**Bosch MEVD17.2.3**

- Grenzen: Holdout eines Datengebers (B38, B38I12, B48), nur als Regression genutzt; eine Regel (QP6) wurde für B38I12 eingeführt, daher nicht unabhängig.
- Mikrocontroller: TC1793 (eigene Analyse (Programmcode dieser Familie dekodiert))
- Fahrzeug: BMW – Motoren B38, B48 (eigene Messdaten: A2L-Projekte des privaten Messbestands (nur Linie))
- Steuergeräteidentifikation: 46 von 46 Abbildern mit Bosch-EPK erkannt, die Familie aber nur als „MEVD“ benannt (Variante 17.2.3 nicht aufgelöst; Messung rc2).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: TriCore-Codebelege (Interpolationsaufrufe, Direktladen, Zeigertripel): Entwicklungsdaten MEVD17.2/MSD80. Funde der in 1.21.0 neuen Codebelege (Kennlinienroutinen, nur im Code erkennbare Achsen) sind einzeln als experimentell gekennzeichnet.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.4.6**

- Grenzen: Nur Namenserkennung über die Bosch-EPK; keine Firmware/Referenz-Paare, Erkennungsqualität unbekannt.
- Benötigt: Originalabbild + passende Hersteller-A2L desselben Softwarestands (mindestens zwei Stände), Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.

**Bosch MG1 (MG1CS001, MG1CS002, MG1CS011, MG1CS201)**

- Grenzen: Drittquelle nennt zusätzlich SPC5777M (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Original-BIN + passende A2L mit EPK
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi/Delco Multec S („D98…“)**

- Grenzen: Kein rechtlich nutzbares Abbild öffentlich gefunden; kein Multec-S-Profil.
- Benötigt: Unverändertes 128-KiB-Original mit Kennungsblock + passende Definition zur selben D-Nummer, je 2 Stände
- Steuergeräteidentifikation: Kein Muster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Denso SH-2 (Subaru 5EAT)**

- Grenzen: RomRaider-Auswahl (Teilreferenz).
- Steuergeräteidentifikation: Keine Kennung in der Datei (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**GM P01**

- Grenzen: Teil-XDF; keine Kennung in der Datei.
- Steuergeräteidentifikation: Keine Kennung in der Datei (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden; nur in der Messung vom 21.10.2026 enthalten.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Hyundai/Kia SIM2K (Hyundai N)**

- Grenzen: Community-XDF; zur Konfidenz-Kalibrierung verwendet. Code-Verweise über Basisregister nicht gelöst. Gemessen, Erkennung unzureichend (bestenfalls 15 von 555 exakt, Präzision höchstens 18%).
- Steuergeräteidentifikation: Kein Muster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden; nur in der Messung vom 21.10.2026 enthalten.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Continental SID208 / SID807 / SID807EVO / SID310 / SID321**

- Benötigt: Original-BIN + A2L
- Mikrocontroller: TC1797, TC298, MPC555, MPC5674F, TC1796, TC1791, TC297 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Continental Simos 8 / 10 / 12 / 18.1 / 18.2 / 18.10 / 19**

- Benötigt: Original-BIN + A2L
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens MS42**

- Grenzen: Community-XDF (vollständig). BIN nur als Regression freigegeben (kein Training).
- Steuergeräteidentifikation: Signatur im Abbild (core/profiles), am Original erkannt (Messung rc2).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: C16x-Codeverweise; mit rc2 gemessen (Entwicklungsdaten).
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens MS43**

- Grenzen: Community-XDF (vollständig). Bis 1.18.2 Trainingsdaten des entfernten Lernmodells; Regeln daran entwickelt.
- Steuergeräteidentifikation: Signatur im Abbild (core/profiles), am Original erkannt (Messung rc2).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: C16x-Codeverweise; mit rc2 gemessen (Entwicklungsdaten).
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens MS45**

- Grenzen: Niedrige Abdeckung (Datensatzformat ohne Kopf). Gemessen, Erkennung unzureichend (bestenfalls 30 von 472 exakt, Präzision höchstens 66%). Prozessor: frühere Katalogangabe C167 widerspricht der Drittquelle (MPC555); ungeklärt.
- Mikrocontroller: MPC555 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Keine Kennung in der Datei (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens MSD80**

- Grenzen: N53/N54 Entwicklungsdaten, N43 Holdout (nur Regression), I8A0S-Vollflash mit Community-Teil-XDF (Entwicklung). Gemessen ohne Lernmodell; die Messung vom 21.10.2026 (37IIA…, mit Lernmodell) ist historisch.
- Mikrocontroller: TC1796 (eigene Analyse (Programmcode dieser Familie dekodiert))
- Fahrzeug: BMW – Motoren N53, N54, N43 (eigene Messdaten: A2L-Projekte des privaten Messbestands (nur Linie))
- Steuergeräteidentifikation: Aus der Datei 0 von 62 Abbildern bestimmbar (keine Kennung); Identität über die EPK-Prüfung einer passenden A2L (Messung rc2).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: TriCore-Codebelege (Interpolationsaufrufe, Direktladen, Zeigertripel): Entwicklungsdaten MEVD17.2/MSD80. Funde der in 1.21.0 neuen Codebelege (Kennlinienroutinen, nur im Code erkennbare Achsen) sind einzeln als experimentell gekennzeichnet.
- Funktionsidentifikation: QP6: wie MEVD17.2; verdeckte Funktionen 50 %: 5 803 falsche Namen. In 1.21.0 ab Werk aus; einschaltbar unter Werkzeuge → Funktionshypothesen anzeigen (experimentell).
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens MSD81 / MSV70 / MSV80**

- Benötigt: Original-BIN + A2L
- Mikrocontroller: TC1796, MPC563 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens MSD85**

- Grenzen: Historische Messung vom 21.10.2026 mit Hersteller-A2L, die lokal nicht mehr vorliegt: am 01.11.2026 nicht wiederholbar. Ein Softwarestand; Identität nur über A2L-EPK.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Keine Kennung in der Datei (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden; nur in der Messung vom 21.10.2026 enthalten.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens MSS60**

- Grenzen: Nur WinOLS-Projekt (.ols) vorhanden.
- Benötigt: Original-BIN + A2L
- Mikrocontroller: MPC563 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Muster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens MSV90**

- Grenzen: Holdout eines Datengebers (N52), nur Regression.
- Mikrocontroller: TC1796 (eigene Analyse (Programmcode dieser Familie dekodiert))
- Fahrzeug: BMW – Motor N52 (eigene Messdaten: A2L-Projekte des privaten Messbestands (nur Linie))
- Steuergeräteidentifikation: Aus der Datei 0 von 35 Abbildern bestimmbar; Identität über die EPK-Prüfung einer passenden A2L (Messung rc2).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: TriCore-Codebelege (Interpolationsaufrufe, Direktladen, Zeigertripel): Entwicklungsdaten MEVD17.2/MSD80. Funde der in 1.21.0 neuen Codebelege (Kennlinienroutinen, nur im Code erkennbare Achsen) sind einzeln als experimentell gekennzeichnet.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Speeduino (Open Source, TunerStudio)**

- Grenzen: Kalibrierabbild aus offizieller Definition (GPL-2.0) und Abstimmungen (CC BY-NC 4.0), mit tools/tunerstudio_image erzeugt. Tabellen liegen vor ihren Achsen (ohne Anzahl-Kopf); dieses Muster erkennt die Suche ohne Definition nicht zuverlässig – für offene Steuergeräte ist die öffentliche .ini die Definition. Gemessen, Erkennung unzureichend (bestenfalls 2 von 20 exakt, Präzision höchstens 75%).
- Steuergeräteidentifikation: Kein Muster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
