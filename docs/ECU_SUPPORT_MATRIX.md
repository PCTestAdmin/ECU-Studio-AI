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
| ECU | 0 | 7 | 0 | 0 | 16 | 239 | 93 | 0 | 355 |
| TCU | 0 | 0 | 0 | 0 | 0 | 1 | 31 | 0 | 32 |

## Motorsteuergeräte (ECU)

| Steuergerät | Hersteller | Architektur | Status | 2D | 1D | Achsen | Code | Funktion | Ident. | Definition | CS prüfen | CS korr. | Messung |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BMW MSS54 | BMW | Motorola CPU32 | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | 🕓 | ⚪ | ⛔ | 🕓 | ⛔ | ⛔ | nur historisch |
| Bosch EDC15C0 | Bosch | C16x/ST10 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Bosch EDC15C2 | Bosch | C16x/ST10 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Bosch EDC15C3 | Bosch | uneinheitlich in der Drittquelle (C16x/ST10 / Infineon AURIX (TriCore) / PowerPC (NXP/ST) / Renesas SuperH) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Bosch EDC15C4 | Bosch | C16x/ST10 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Bosch EDC15C5 | Bosch | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Bosch EDC15C6 | Bosch | C16x/ST10 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Bosch EDC15C7 | Bosch | uneinheitlich in der Drittquelle (C16x/ST10 / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Bosch EDC15M | Bosch | uneinheitlich in der Drittquelle (C16x/ST10 / Infineon AURIX (TriCore) / Infineon TriCore (AUDO)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Bosch EDC15P+ | Bosch | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / Renesas SuperH) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Bosch EDC15VM+ | Bosch | uneinheitlich in der Drittquelle (Infineon TriCore (AUDO) / Renesas SuperH) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Bosch EDC16C1 | Bosch | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16C2 | Bosch | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16C3 | Bosch | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16C31 | Bosch | PowerPC (MPC5xx) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | ⛔ | ⚪ | 🕓 | 🕓 | 🧪 | ⛔ | nur historisch |
| Bosch EDC16C34 | Bosch | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16C35 | Bosch | PowerPC (NXP/ST) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | ⛔ | ⚪ | 🕓 | 🕓 | 🧪 | ⛔ | nur historisch |
| Bosch EDC16C36 | Bosch | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16C39 | Bosch | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16C8 | Bosch | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16C9 | Bosch | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16CP31 | Bosch | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16CP34 | Bosch | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16CP35 | Bosch | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16U1 | Bosch | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16U31 | Bosch | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC16U34 | Bosch | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17C10 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17C19 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17C41 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17C46 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17C49 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17C50 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17C54 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17C56 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17C60 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17C64 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17C69 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17C74 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17C84 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17CP02 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17CP04 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17CP09 | Bosch | Infineon TriCore (AUDO) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | 🕓 | ⚪ | 🕓 | 🕓 | 🧪 | ⛔ | nur historisch |
| Bosch EDC17CP14 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17CP20 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17CP24 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17CP44 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17CP45 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17CP46 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17CP54 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch EDC17CP57 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch M4.4 | Bosch | 8051 | 🕓 Historisch gemessen | 🕓 | 🕓 | ⚪ | 🕓 | ⚪ | 🕓 | 🕓 | ⛔ | ⛔ | nur historisch |
| Bosch MD1CP001 | Bosch | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CP002 | Bosch | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CP004 | Bosch | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / PowerPC (NXP/ST)) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CP006 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CP007 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CP010 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CP011 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CP014 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CP017 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CP027 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CP032 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CP061 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CP062 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS001 | Bosch | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / PowerPC (NXP/ST)) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS003 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS004 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS005 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS006 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS008 | Bosch | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS012 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS014 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS015 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS016 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS018 | Bosch | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / PowerPC (NXP/ST)) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS025 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS027 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS064 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS069 | Bosch | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / Infineon TriCore (AUDO) / PowerPC (NXP/ST) / Renesas SuperH) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS089 | Bosch | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / Infineon TriCore (AUDO) / PowerPC (NXP/ST) / Renesas SuperH) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS104 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS115 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MD1CS199 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch ME17.0.3 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.1.6 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.2.1 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.3.0 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.5.20 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.5.24 | Bosch | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.5.26 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.7.20 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.7.8 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.8.10 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.8.31 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.8.32 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.8.33 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.8.42 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.8.5 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.1 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.11 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.11.1 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.12 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.20 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.21 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.21.1 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.23 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.5 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.51 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.52 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.53 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.55 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.6 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.64 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.9.74 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch ME17.U.6 | Bosch | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⛔ | – |
| Bosch ME7 (Volvo) | Bosch | C16x/ST10 | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | 🕓 | ⚪ | 🕓 | 🕓 | 🔵 | 🟡 | nur historisch |
| Bosch ME7.1 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | 🧪 | – |
| Bosch ME7.1.1 | Bosch | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch ME7.4.4 | Bosch | C16x/ST10 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch ME7.4.5 | Bosch | C16x/ST10 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch ME7.5 | Bosch | C16x/ST10 | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | 🕓 | ⚪ | 🕓 | 🕓 | 🔵 | 🟡 | nur historisch |
| Bosch ME7.6.2 | Bosch | C16x/ST10 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch ME7.6.3 | Bosch | uneinheitlich in der Drittquelle (C16x/ST10 / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch ME7.7.0 | Bosch | C16x/ST10 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch ME7.9.10 | Bosch | C16x/ST10 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch ME7.9.5 | Bosch | C16x/ST10 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch ME7.9.51 | Bosch | Infineon AURIX (TriCore) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch ME7.9.52 | Bosch | uneinheitlich in der Drittquelle (C16x/ST10 / Infineon TriCore (AUDO)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch ME9 | Bosch | PowerPC | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | 🔵 | ⛔ | ⚪ | 🟡 | 🔵 | ✅ | 🟡 | 2026-11-26, 1.21.0-rc2 |
| Bosch ME9.0C | Bosch | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch ME9.2.1 | Bosch | PowerPC | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | ⛔ | ⚪ | 🕓 | 🕓 | ✅ | 🟡 | nur historisch |
| Bosch ME9.6.1 | Bosch | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch ME9.7 | Bosch | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch MED17.0 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.0.1 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.0.7 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.1.1 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.1.10 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.1.12 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.1.21 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.1.27 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.1.6 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.1.61 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.1.62 | Bosch | Infineon TriCore (AUDO) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | 🕓 | ⚪ | 🕓 | 🕓 | 🧪 | ⛔ | nur historisch |
| Bosch MED17.2 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.3.1 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.3.3 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.3.4 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.3.5 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.4 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.4.2 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.4.4 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.5 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.5.1 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.5.2 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.5.20 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.5.21 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.5.25 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.5.5 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.7.1 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.7.2 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.7.3 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.7.3.1 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.7.5 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.7.7 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.8.10 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.8.3 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.8.31 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.8.32 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.8.33 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.810.1 | Bosch | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.9.3 | Bosch | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.9.7 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.9.8 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED17.9.9 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MED9.1 | Bosch | PowerPC (NXP/ST) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | ⛔ | ⚪ | 🕓 | 🕓 | ✅ | 🟡 | nur historisch |
| Bosch MED9.1.2 | Bosch | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | 🧪 | 🧪 | – |
| Bosch MED9.5.10 | Bosch | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | 🧪 | 🧪 | – |
| Bosch MED9.6.1 | Bosch | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | 🧪 | 🧪 | – |
| Bosch MED9.7 | Bosch | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | 🧪 | 🧪 | – |
| Bosch MEV17.2 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEV17.2.1 | Bosch | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEV17.2.2 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEV17.4 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEV17.4.2 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEVD17.2 | Bosch | Infineon TriCore (AUDO) | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | 🔵 | 🧪 | 🧪 | 🟡 | 🔵 | 🧪 | ⛔ | 2026-11-26, 1.21.0-rc2 |
| Bosch MEVD17.2.2 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEVD17.2.3 | Bosch | Infineon TriCore (AUDO) | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | 🔵 | 🧪 | ⚪ | 🔵 | 🔵 | 🧪 | ⛔ | 2026-11-26, 1.21.0-rc2 |
| Bosch MEVD17.2.4 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEVD17.2.5 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEVD17.2.6 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEVD17.2.7 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEVD17.2.8 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEVD17.2.9 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEVD17.2.G | Bosch | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⛔ | – |
| Bosch MEVD17.2.H | Bosch | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⛔ | – |
| Bosch MEVD17.4.2 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEVD17.4.4 | Bosch | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MEVD17.4.6 | Bosch | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | 🧪 | ⛔ | – |
| Bosch MG1CP002 | Bosch | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CP003 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CP004 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CP777 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CP994 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS001 | Bosch | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS002 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS003 | Bosch | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS008 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS011 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS015 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS016 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS017 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS018 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS019 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS024 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS028 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS031 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS032 | Bosch | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS036 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS038 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS039 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS040 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS042 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS046 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS047 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS049 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS055 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS060 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS080 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS100 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS111 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS142 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS163 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS164 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS201 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS202 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS203 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS211 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS221 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS623 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Bosch MG1CS701 | Bosch | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Delphi DCM1.2 | Delphi | uneinheitlich in der Drittquelle (C16x/ST10 / Infineon TriCore (AUDO)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Delphi DCM3.1 | Delphi | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Delphi DCM3.2AP | Delphi | uneinheitlich in der Drittquelle (Infineon TriCore (AUDO) / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Delphi DCM3.4 | Delphi | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Delphi DCM3.5 | Delphi | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Delphi DCM3.7 | Delphi | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Delphi DCM3.7AP | Delphi | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / Infineon TriCore (AUDO) / PowerPC (NXP/ST) / Renesas SuperH) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Delphi DCM6.1 | Delphi | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Delphi DCM6.2A | Delphi | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Delphi DCM6.2AP | Delphi | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / Infineon TriCore (AUDO) / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Delphi DCM7.1A | Delphi | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Delphi DCM7.1AP | Delphi | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / Infineon TriCore (AUDO)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Delphi DCM7.1B | Delphi | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Delphi/Delco Multec S („D98…“) | Delphi/Delco | Motorola HC12 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Denso D03 | Denso | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Denso RF7 | Denso | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Denso RF8 | Denso | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Denso SH-2 (Subaru 5EAT) | Denso | Renesas SuperH | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | ⛔ | ⚪ | 🕓 | 🕓 | ⛔ | ⛔ | nur historisch |
| Denso SH12 | Denso | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| GM P01 | GM/Delco | Motorola 68k | 🕓 Historisch gemessen | 🕓 | 🕓 | ⚪ | 🕓 | ⚪ | 🕓 | 🕓 | ⛔ | ⛔ | nur historisch |
| GM/Delco E38 | GM/Delco | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| GM/Delco E39 | GM/Delco | uneinheitlich in der Drittquelle (Infineon TriCore (AUDO) / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| GM/Delco E67 | GM/Delco | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| GM/Delco E78 | GM/Delco | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| GM/Delco E80 | GM/Delco | uneinheitlich in der Drittquelle (Infineon TriCore (AUDO) / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| GM/Delco E82 | GM/Delco | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| GM/Delco E83 | GM/Delco | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| GM/Delco E84 | GM/Delco | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| GM/Delco E87 | GM/Delco | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| GM/Delco E92 | GM/Delco | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| GM/Delco E98 | GM/Delco | uneinheitlich in der Drittquelle (PowerPC (NXP/ST) / Renesas SuperH) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Hitachi BED434 | Hitachi | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Hitachi BED501 | Hitachi | Renesas RH850/V850 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Hitachi BED510 | Hitachi | Renesas RH850/V850 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Hitachi BEM549 | Hitachi | Renesas RH850/V850 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Hyundai Kefico CPEGD2.20.1 | Hyundai Kefico | uneinheitlich in der Drittquelle (Infineon TriCore (AUDO) / Renesas SuperH) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Hyundai Kefico CPEGD3.20.1 | Hyundai Kefico | Infineon AURIX (TriCore) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Hyundai Kefico CPEGP3.20.2 | Hyundai Kefico | Infineon AURIX (TriCore) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Hyundai/Kia SIM2K (Hyundai N) | Hyundai Kefico | Infineon TriCore | 🕓 Historisch gemessen | 🕓 | 🕓 | ⚪ | 🕓 | ⚪ | ⛔ | 🕓 | ⛔ | ⛔ | nur historisch |
| Keihin KTKS | Keihin | Renesas RH850/V850 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Keihin KTKZ | Keihin | Renesas RH850/V850 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Keihin M3C | Keihin | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / NXP S12) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Magneti Marelli 8GMF | Magneti Marelli | uneinheitlich in der Drittquelle (PowerPC (NXP/ST) / Renesas SuperH) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Magneti Marelli 8GMK | Magneti Marelli | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Magneti Marelli 8GMW | Magneti Marelli | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Magneti Marelli 8GSF | Magneti Marelli | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Magneti Marelli IAW 4HV | Magneti Marelli | uneinheitlich in der Drittquelle (C16x/ST10 / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Magneti Marelli MJD6 | Magneti Marelli | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Magneti Marelli MJD8F2 | Magneti Marelli | uneinheitlich in der Drittquelle (Infineon TriCore (AUDO) / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Magneti Marelli MJD8F3 | Magneti Marelli | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Magneti Marelli MJD9DF | Magneti Marelli | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Mitsubishi Electric MH8115F | Mitsubishi Electric | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Mitsubishi Electric MH8610F | Mitsubishi Electric | Renesas RH850/V850 | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Siemens MS42 | Siemens/Continental | C16x/ST10 | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | ⚪ | 🔵 | ⚪ | 🔵 | 🔵 | ⛔ | ⛔ | 2026-11-29, 1.21.0-rc2 |
| Siemens MS43 | Siemens/Continental | C16x/ST10 | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | 🔵 | 🔵 | ⚪ | 🔵 | 🔵 | ⛔ | ⛔ | 2026-11-29, 1.21.0-rc2 |
| Siemens MS45 | Siemens/Continental | PowerPC (NXP/ST) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | ⛔ | ⚪ | 🕓 | 🕓 | ⛔ | ⛔ | nur historisch |
| Siemens MSD80 | Siemens/Continental | Infineon TriCore (AUDO) | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | 🔵 | 🧪 | 🧪 | 🟡 | 🔵 | ⛔ | ⛔ | 2026-11-29, 1.21.0-rc2 |
| Siemens MSD85 | Siemens/Continental | Infineon TriCore (AUDO) | 🕓 Historisch gemessen | 🕓 | 🕓 | 🕓 | 🕓 | ⚪ | 🕓 | 🕓 | ⛔ | ⛔ | nur historisch |
| Siemens MSS60 | Siemens/Continental | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Siemens MSV90 | Siemens/Continental | Infineon TriCore (AUDO) | 🔵 Auf Entwicklungsdaten gemessen | 🔵 | 🔵 | 🔵 | 🧪 | ⚪ | 🟡 | 🔵 | ⛔ | ⛔ | 2026-11-26, 1.21.0-rc2 |
| Siemens/Continental MS41 | Siemens/Continental | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental MSD81 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental MSD87 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental MSS65 | Siemens/Continental | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental MSV70 | Siemens/Continental | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental MSV80 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID201 | Siemens/Continental | Renesas SuperH | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID202 | Siemens/Continental | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID203 | Siemens/Continental | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID204 | Siemens/Continental | uneinheitlich in der Drittquelle (PowerPC (NXP/ST) / Renesas SuperH) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID206 | Siemens/Continental | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID208 | Siemens/Continental | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / Infineon TriCore (AUDO)) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID209 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID211 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID301 | Siemens/Continental | uneinheitlich in der Drittquelle (PowerPC (NXP/ST) / Renesas RH850/V850) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID305 | Siemens/Continental | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID306 | Siemens/Continental | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID307 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID309 | Siemens/Continental | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID310 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID321 | Siemens/Continental | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID801 | Siemens/Continental | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID803 | Siemens/Continental | PowerPC (NXP/ST) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID803A | Siemens/Continental | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID804 | Siemens/Continental | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID805 | Siemens/Continental | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID806 | Siemens/Continental | C16x/ST10 | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID807 | Siemens/Continental | uneinheitlich in der Drittquelle (Infineon TriCore (AUDO) / PowerPC (NXP/ST)) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental SID807EVO | Siemens/Continental | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 10.11 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 10.20 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 10.22 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 12.1 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 12.2 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 16.11 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 16.21 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 18.1 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 18.10 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 18.2 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 19.2 | Siemens/Continental | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 19.3 | Siemens/Continental | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 19.6 | Siemens/Continental | Infineon AURIX (TriCore) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 3 | Siemens/Continental | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 7 | Siemens/Continental | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 8.2 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 8.3 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 8.4 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Siemens/Continental Simos 8.5 | Siemens/Continental | Infineon TriCore (AUDO) | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| Speeduino (Open Source, TunerStudio) | Speeduino (Open Source) | AVR / ARM | 🕓 Historisch gemessen | 🕓 | 🕓 | ⚪ | ⛔ | ⚪ | ⛔ | 🕓 | ⛔ | ⛔ | nur historisch |
| Transtron TTI | Transtron | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Valeo V46.13 | Valeo | uneinheitlich in der Drittquelle (C16x/ST10 / Infineon TriCore (AUDO)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Valeo VD46.1 | Valeo | uneinheitlich in der Drittquelle (C16x/ST10 / Renesas SuperH) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Visteon DCU102 | Visteon | uneinheitlich in der Drittquelle (C16x/ST10 / Renesas SuperH) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |

## Getriebesteuergeräte (TCU)

| Steuergerät | Hersteller | Architektur | Status | 2D | 1D | Achsen | Code | Funktion | Ident. | Definition | CS prüfen | CS korr. | Messung |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aisin AL1000 | Aisin | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Aisin AL450 | Aisin | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Aisin AQ450 | Aisin | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| GM/Delco T87 | GM/Delco | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| GM/Delco T93 | GM/Delco | uneinheitlich in der Drittquelle (C16x/ST10 / Infineon AURIX (TriCore) / PowerPC (NXP/ST)) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Getrag 7DCT300 | Getrag | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Mercedes-Benz 7G-Tronic | Mercedes-Benz | – | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Mercedes-Benz 9G-Tronic | Mercedes-Benz | – | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Mercedes-Benz VGS-NAG3 | Mercedes-Benz | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Mercedes-Benz VGS4-NAG2 | Mercedes-Benz | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| Siemens GS20 | Siemens/Continental | – | 🏷️ Identifikation vorhanden | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | 🧪 | ⚪ | ⛔ | ⛔ | – |
| ZF 6HP | ZF | PowerPC (NXP/ST) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| ZF 8HP Gen3 | ZF | Infineon AURIX (TriCore) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| ZF 8HP45-845RE | ZF | uneinheitlich in der Drittquelle (PowerPC (NXP/ST) / Renesas SuperH) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| ZF 8HP70 | ZF | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / PowerPC (NXP/ST) / Renesas SuperH) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| ZF 8HP75 | ZF | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| ZF 8HP90 | ZF | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| ZF 8HP95 | ZF | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| ZF 9HP | ZF | – | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| VW-Konzern DL382 | nicht angegeben | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| VW-Konzern DL501 | nicht angegeben | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| VW-Konzern DQ200 | nicht angegeben | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| VW-Konzern DQ200 (MQB) | nicht angegeben | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| VW-Konzern DQ200G2 | nicht angegeben | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| VW-Konzern DQ250 (MQB) | nicht angegeben | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| VW-Konzern DQ250E | nicht angegeben | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| VW-Konzern DQ250F | nicht angegeben | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| VW-Konzern DQ380 | nicht angegeben | uneinheitlich in der Drittquelle (Infineon AURIX (TriCore) / Infineon TriCore (AUDO) / Renesas SuperH) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| VW-Konzern DQ381 | nicht angegeben | Renesas SuperH | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| VW-Konzern DQ400E | nicht angegeben | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| VW-Konzern DQ500 | nicht angegeben | Infineon TriCore (AUDO) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |
| VW-Konzern DQ500 (MQB) | nicht angegeben | uneinheitlich in der Drittquelle (PowerPC (NXP/ST) / Renesas SuperH) | ⚪ Nicht getestet | ⚪ | ⚪ | ⚪ | ⚪ | ⚪ | ⛔ | ⚪ | ⛔ | ⛔ | – |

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

**Bosch EDC15C0**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: C167 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC15C2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: C167 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC15C3**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: C167, SH72569, SPC572L64, TC299 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC15C4**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: C167 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC15C5**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72513 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC15C6**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: C167 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC15C7**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: C167, MPC5554 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC15M**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: C167, TC1767, TC277 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC15P+**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72549, TC375 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC15VM+**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH7059, SH72549, TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16C1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC556 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16C2**

- Grenzen: Drittquelle nennt zusätzlich TC1797 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC556 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16C3**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC556, SPC572L64 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16C31**

- Grenzen: Historische Messung vom 21.10.2026 mit Hersteller-A2L, die lokal nicht mehr vorliegt: am 01.11.2026 nicht wiederholbar. Ein Softwarestand. Datei nennt C31 und C35 – Familie per Kennung mehrdeutig. Drittquelle nennt zusätzlich TC299, TC389 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Steuergeräteidentifikation: Mehrdeutig: Datei nennt C31 und C35 (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.

**Bosch EDC16C34**

- Grenzen: Drittquelle nennt zusätzlich C167 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC562 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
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

**Bosch EDC16C36**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC562, MPC564, MPC5674F (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16C39**

- Grenzen: Drittquelle nennt zusätzlich SH705x, TC1767 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5554, MPC562, SPC5777M (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16C8**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC556 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16C9**

- Grenzen: Drittquelle nennt zusätzlich TC1767 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC556 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16CP31**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC564 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16CP34**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC564 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16CP35**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC562, MPC564 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16U1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC556 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16U31**

- Grenzen: Drittquelle nennt zusätzlich TC1767 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC562, MPC564 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC16U34**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC562 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: EDC16-Bereiche rechnerisch implementiert; OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C10**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796, TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C19**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1792 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C41**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C46**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C49**

- Grenzen: Drittquelle nennt zusätzlich MPC561 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767, TC1782, TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C50**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C54**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C56**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C60**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C64**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C69**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793, TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C74**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17C84**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1782 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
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

**Bosch EDC17CP04**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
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

**Bosch EDC17CP14**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17CP20**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17CP24**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17CP44**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17CP45**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17CP46**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17CP54**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch EDC17CP57**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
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

**Bosch MD1CP001**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SPC5777M (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CP002**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SPC5777M (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CP004**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SPC5777M, TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CP006**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CP007**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CP010**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC389 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CP011**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC387 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CP014**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CP017**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CP027**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CP032**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC299 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CP061**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CP062**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC389 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS001**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SPC5777M, TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS003**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS004**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS005**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS006**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS008**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Bosch MD1CS012**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS014**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC299 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS015**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC399 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS016**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC399 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS018**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SPC58N, TC299, TC375 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS025**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC387 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS027**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC387 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS064**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC399 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS069**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5566, SH72544, SH72549, TC1762, TC1767, TC299 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS089**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5566, SH7254x, TC1767, TC1797, TC277, TC299 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS104**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC387, TC389 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS115**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC399 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MD1CS199**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC389 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.0.3**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1724 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.1.6**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.2.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.3.0**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1724 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.5.20**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.5.24**

- Grenzen: Drittquelle nennt zusätzlich TC389 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.

**Bosch ME17.5.26**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1724, TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.7.20**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1782 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.7.8**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.8.10**

- Grenzen: Drittquelle nennt zusätzlich SPC563M64, TC298 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1728 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.8.31**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.8.32**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.8.33**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.8.42**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1762 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.8.5**

- Grenzen: Drittquelle nennt zusätzlich MPC555, SPC564A80 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1762 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.11**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1762 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.11.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1762 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.12**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1762 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.20**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1782 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.21**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1724 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.21.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1724 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.23**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1724 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.5**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1762 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.51**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1762 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.52**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1762, TC1782 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.53**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1782 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.55**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1724 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.6**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.64**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1724 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.9.74**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1762 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME17.U.6**

- Grenzen: Drittquelle nennt zusätzlich TC277 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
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

**Bosch ME7.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1724 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Multipoint unabhängig belegt; zusätzlich ROMSYS, CRC-Tabelle, Hauptdaten-Prüfsumme, Hauptprogramm am Original ME7.5 gemessen (8/8). Hauptdaten-CRC32 nicht unterstützt.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME7.1.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Multipoint unabhängig belegt; zusätzlich ROMSYS, CRC-Tabelle, Hauptdaten-Prüfsumme, Hauptprogramm am Original ME7.5 gemessen (8/8). Hauptdaten-CRC32 nicht unterstützt.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME7.4.4**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: C167 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Multipoint unabhängig belegt; zusätzlich ROMSYS, CRC-Tabelle, Hauptdaten-Prüfsumme, Hauptprogramm am Original ME7.5 gemessen (8/8). Hauptdaten-CRC32 nicht unterstützt.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME7.4.5**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: ST10F275 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Multipoint unabhängig belegt; zusätzlich ROMSYS, CRC-Tabelle, Hauptdaten-Prüfsumme, Hauptprogramm am Original ME7.5 gemessen (8/8). Hauptdaten-CRC32 nicht unterstützt.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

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

**Bosch ME7.6.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: ST10F276 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Multipoint unabhängig belegt; zusätzlich ROMSYS, CRC-Tabelle, Hauptdaten-Prüfsumme, Hauptprogramm am Original ME7.5 gemessen (8/8). Hauptdaten-CRC32 nicht unterstützt.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME7.6.3**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SPC564A80, ST10F276 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Multipoint unabhängig belegt; zusätzlich ROMSYS, CRC-Tabelle, Hauptdaten-Prüfsumme, Hauptprogramm am Original ME7.5 gemessen (8/8). Hauptdaten-CRC32 nicht unterstützt.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME7.7.0**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: ST10F276 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Multipoint unabhängig belegt; zusätzlich ROMSYS, CRC-Tabelle, Hauptdaten-Prüfsumme, Hauptprogramm am Original ME7.5 gemessen (8/8). Hauptdaten-CRC32 nicht unterstützt.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME7.9.10**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: ST10F275 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Multipoint unabhängig belegt; zusätzlich ROMSYS, CRC-Tabelle, Hauptdaten-Prüfsumme, Hauptprogramm am Original ME7.5 gemessen (8/8). Hauptdaten-CRC32 nicht unterstützt.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME7.9.5**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: ST10F276 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Multipoint unabhängig belegt; zusätzlich ROMSYS, CRC-Tabelle, Hauptdaten-Prüfsumme, Hauptprogramm am Original ME7.5 gemessen (8/8). Hauptdaten-CRC32 nicht unterstützt.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME7.9.51**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC277 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Multipoint unabhängig belegt; zusätzlich ROMSYS, CRC-Tabelle, Hauptdaten-Prüfsumme, Hauptprogramm am Original ME7.5 gemessen (8/8). Hauptdaten-CRC32 nicht unterstützt.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME7.9.52**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: ST10F276, TC1782 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Multipoint unabhängig belegt; zusätzlich ROMSYS, CRC-Tabelle, Hauptdaten-Prüfsumme, Hauptprogramm am Original ME7.5 gemessen (8/8). Hauptdaten-CRC32 nicht unterstützt.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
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

**Bosch ME9.0C**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC562 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Bosch-Multipoint-Tabellen: 199/199 Herstellerwerte in drei Originalen (ME7.x, ME9, MED9); deckt nur die Tabellen ab.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME9.2.1**

- Grenzen: Ein Softwarestand; keine Kennung in der Datei.
- Steuergeräteidentifikation: Keine Kennung in der Datei (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Bosch-Multipoint-Tabellen: 199/199 Herstellerwerte in drei Originalen (ME7.x, ME9, MED9); deckt nur die Tabellen ab.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau.

**Bosch ME9.6.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC562, SPC564A80 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Bosch-Multipoint-Tabellen: 199/199 Herstellerwerte in drei Originalen (ME7.x, ME9, MED9); deckt nur die Tabellen ab.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch ME9.7**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC563 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Bosch-Multipoint-Tabellen: 199/199 Herstellerwerte in drei Originalen (ME7.x, ME9, MED9); deckt nur die Tabellen ab.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.0**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767, TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.0.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.0.7**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1782 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.1.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796, TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.1.10**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.1.12**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.1.21**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.1.27**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.1.6**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.1.61**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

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

**Bosch MED17.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766, TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.3.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.3.3**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.3.4**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.3.5**

- Grenzen: Drittquelle nennt zusätzlich MPC5674F (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.4**

- Grenzen: Drittquelle nennt zusätzlich ST10F276 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766, TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.4.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.4.4**

- Grenzen: Drittquelle nennt zusätzlich ST10F276 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.5**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.5.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.5.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.5.20**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.5.21**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1782 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.5.25**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1782 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.5.5**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766, TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.7.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.7.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.7.3**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.7.3.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.7.5**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.7.7**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.8.10**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1782 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.8.3**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.8.31**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.8.32**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.8.33**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.810.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1782 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.9.3**

- Grenzen: Drittquelle nennt zusätzlich R7F701202 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.

**Bosch MED17.9.7**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.9.8**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED17.9.9**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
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

**Bosch MED9.1.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC564 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Bosch-Multipoint-Tabellen: 199/199 Herstellerwerte in drei Originalen (ME7.x, ME9, MED9); deckt nur die Tabellen ab.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED9.5.10**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC562 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Bosch-Multipoint-Tabellen: 199/199 Herstellerwerte in drei Originalen (ME7.x, ME9, MED9); deckt nur die Tabellen ab.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED9.6.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC562 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Bosch-Multipoint-Tabellen: 199/199 Herstellerwerte in drei Originalen (ME7.x, ME9, MED9); deckt nur die Tabellen ab.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MED9.7**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC563 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Verfahren an Originalen anderer Varianten belegt (Bosch-Multipoint-Tabellen: 199/199 Herstellerwerte in drei Originalen (ME7.x, ME9, MED9); deckt nur die Tabellen ab.); an dieser Variante nicht geprüft.
- Checksum-Korrektur: Nur Multipoint-Tabellen, nur bei eindeutiger Identifikation oder ausreichendem Beleg am Original; Vorschau. An dieser Variante nicht geprüft.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEV17.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766, TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEV17.2.1**

- Grenzen: Drittquelle nennt zusätzlich MPC555 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.

**Bosch MEV17.2.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEV17.4**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEV17.4.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.2**

- Grenzen: Nur BMW-N55-Stände eines Datengebers (Entwicklungsdaten). Präzision nicht ausweisbar (A2L beschreibt nicht jede Tabelle). TriCore-Codeerkennung experimentell.
- Fahrzeug: BMW – Motor N55 (Herstellerunterlage: BMW-Schulungsunterlage N55 (DME MEVD17.2), https://manualslib.com/manual/1590417/Bmw-N55.html?page=87)
- Fahrzeug: BMW – Motor N55 (eigene Messdaten: A2L-Projekte des privaten Messbestands (nur Linie))
- Steuergeräteidentifikation: 18 von 18 Abbildern (9 Vollflash, 9 Kalibrierbereiche) über die Bosch-EPK benannt: 14 × MEVD17.2, 4 × nur Plattform MED17 (Messung rc2). Seit 1.22 nennen diese 4 MEVD17.2 als Alternative mit Beleg (EPK-Projekt), nicht als Ergebnis.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: TriCore-Codebelege (Interpolationsaufrufe, Direktladen, Zeigertripel): Entwicklungsdaten MEVD17.2/MSD80. Funde der in 1.21.0 neuen Codebelege (Kennlinienroutinen, nur im Code erkennbare Achsen) sind einzeln als experimentell gekennzeichnet.
- Funktionsidentifikation: QP6: ohne Definition keine Namen; mit Teil-Definition bei bekannten Funktionen hohe Präzision, bei unbekannten nur falsche Namen (verdeckte Funktionen 50 %: 520 falsch). In 1.21.0 ab Werk aus; einschaltbar unter Werkzeuge → Funktionshypothesen anzeigen (experimentell).
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.

**Bosch MEVD17.2.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796, TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.2.3**

- Grenzen: Holdout eines Datengebers (B38, B38I12, B48), nur als Regression genutzt; eine Regel (QP6) wurde für B38I12 eingeführt, daher nicht unabhängig.
- Mikrocontroller: TC1793 (eigene Analyse (Programmcode dieser Familie dekodiert))
- Fahrzeug: BMW – Motoren B38, B48 (eigene Messdaten: A2L-Projekte des privaten Messbestands (nur Linie))
- Fahrzeug: BMW – B38 (z. B. 218i), B48 (z. B. 220i); F20/F22/F30/F32/F46/F48 (Drittquelle (nicht vom Hersteller): Leebmann24, Teileseite DME MEVD17.2.3, https://www.leebmann24.com/hr/en/product/bmw-base-control-unit-dme-mevd-1723-10092612)
- Steuergeräteidentifikation: Seit 1.22 46 von 46 Abbildern als MEVD17.2.3 benannt (EPK „MEVD“ + Klartext; Regel an diesen Entwicklungsdaten entworfen, nicht unabhängig). Mit rc2 nur „MEVD“.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: TriCore-Codebelege (Interpolationsaufrufe, Direktladen, Zeigertripel): Entwicklungsdaten MEVD17.2/MSD80. Funde der in 1.21.0 neuen Codebelege (Kennlinienroutinen, nur im Code erkennbare Achsen) sind einzeln als experimentell gekennzeichnet.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.2.4**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.2.5**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.2.6**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.2.7**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.2.8**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.2.9**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.2.G**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.2.H**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.4.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: MED17/EDC17-Blöcke rechnerisch implementiert (EDC17CP09: 8 von 11 Strukturen bestätigt); OEM-Nachweis fehlt.
- Checksum-Korrektur: Korrektur gesperrt bis zum OEM-Nachweis.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MEVD17.4.4**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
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

**Bosch MG1CP002**

- Grenzen: Drittquelle nennt zusätzlich SPC572L64, SPC5777M (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Bosch MG1CP003**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC389 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CP004**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC389 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CP777**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC387 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CP994**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC399 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS001**

- Grenzen: Drittquelle nennt zusätzlich SPC5777M (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Bosch MG1CS002**

- Grenzen: Drittquelle nennt zusätzlich SPC5777M (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS003**

- Grenzen: Drittquelle nennt zusätzlich SPC5777M (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Bosch MG1CS008**

- Grenzen: Drittquelle nennt zusätzlich SPC5777M (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS011**

- Grenzen: Drittquelle nennt zusätzlich SPC5777M (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS015**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC277 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS016**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC275 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS017**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS018**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS019**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS024**

- Grenzen: Drittquelle nennt zusätzlich TC1782 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS028**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS031**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298, TC299 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS032**

- Grenzen: Drittquelle nennt zusätzlich SPC58N (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Bosch MG1CS036**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC399 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS038**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC399 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS039**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC389 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS040**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC399 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS042**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS046**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC389 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS047**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC299 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS049**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS055**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC389 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS060**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC387 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS080**

- Grenzen: Drittquelle nennt zusätzlich MPC562, TC1797 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC275 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS100**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC389 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS111**

- Grenzen: Drittquelle nennt zusätzlich SPC5777M (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS142**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC387 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS163**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS164**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC387 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS201**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Fahrzeug: BMW – Motoren B46, B48 (DME_84T1) (Drittquelle (nicht vom Hersteller): RPM Motorsport, Produktseite DME-Programmierung MG1CS201, https://www.rpmmotorsport.net/collections/pages-used-dme-programming/products/bmw-f-series-used-dme-ecu-replacement-programming-bosch-mg1cs201-dme_84t1)
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS202**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC389 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS203**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC399 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS211**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC387 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS221**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC389, TC399 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS623**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC389 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Bosch MG1CS701**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC387 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi DCM1.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: ST10F280, TC1724 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi DCM3.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC555 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi DCM3.2AP**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC563, TC1791 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi DCM3.4**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH7059 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi DCM3.5**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5566 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi DCM3.7**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72543 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi DCM3.7AP**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72513, SPC564A80, TC1791, TC277 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi DCM6.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi DCM6.2A**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5566, TC297 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi DCM6.2AP**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5674F, SPC5673, SPC5674, TC1782, TC1797, TC277 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi DCM7.1A**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72513 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi DCM7.1AP**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1724, TC277 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Delphi DCM7.1B**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5674F, TC297 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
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

**Denso D03**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72543 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Denso RF7**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH7058, SH7059 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Denso RF8**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH7058, SH7059 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Denso SH-2 (Subaru 5EAT)**

- Grenzen: RomRaider-Auswahl (Teilreferenz).
- Steuergeräteidentifikation: Keine Kennung in der Datei (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Denso SH12**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72543 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**GM P01**

- Grenzen: Teil-XDF; keine Kennung in der Datei.
- Steuergeräteidentifikation: Keine Kennung in der Datei (21.10.2026).
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden; nur in der Messung vom 21.10.2026 enthalten.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**GM/Delco E38**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC561, MPC562, TC277 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**GM/Delco E39**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5566, SPC58E, TC1792 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**GM/Delco E67**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5566, MPC562, MPC565, TC297 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**GM/Delco E78**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5566, TC297 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**GM/Delco E80**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5566, MPC5676R, TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**GM/Delco E82**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5676R, SPC58E (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**GM/Delco E83**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5565, MPC5566 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**GM/Delco E84**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5566, MPC565, MPC5676R (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**GM/Delco E87**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5565, MPC5566 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**GM/Delco E92**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC561, MPC5674F, MPC5676R (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**GM/Delco E98**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5674F, MPC5676R, SH705x (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Hitachi BED434**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72533 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Hitachi BED501**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: R7F701202 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Hitachi BED510**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: R7F701202 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Hitachi BEM549**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: R7F701xxx (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Hyundai Kefico CPEGD2.20.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72513, TC1782 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Hyundai Kefico CPEGD3.20.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC277 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Hyundai Kefico CPEGP3.20.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC275 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Hyundai/Kia SIM2K (Hyundai N)**

- Grenzen: Community-XDF; zur Konfidenz-Kalibrierung verwendet. Code-Verweise über Basisregister nicht gelöst. Gemessen, Erkennung unzureichend (bestenfalls 15 von 555 exakt, Präzision höchstens 18%).
- Steuergeräteidentifikation: Kein Muster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden; nur in der Messung vom 21.10.2026 enthalten.
- Skalierung und Einheiten: Datentyp ohne Definition gemessen; Faktor und Einheit nur aus einer Definition.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Keihin KTKS**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: RH850 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Keihin KTKZ**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: RH850 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Keihin M3C**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MC9S12, TC297 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Magneti Marelli 8GMF**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5553, MPC5565, SH7058, SH7059 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Magneti Marelli 8GMK**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5674F, SPC564A80, TC234 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Magneti Marelli 8GMW**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5565 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Magneti Marelli 8GSF**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SPC564A80 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Magneti Marelli IAW 4HV**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SPC563M64, ST10F296 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Magneti Marelli MJD6**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5565, MPC563 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Magneti Marelli MJD8F2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5565, TC1793 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Magneti Marelli MJD8F3**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5553, MPC5565, SPC564A70, SPC58N (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Magneti Marelli MJD9DF**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5565, MPC5644A, MPC5674F, TC297 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Mitsubishi Electric MH8115F**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72531 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Mitsubishi Electric MH8610F**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: RH850 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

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

**Siemens/Continental MS41**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Softwarekennung im Abbild (core/profiles); im aktuellen Messbestand keine MS41-Datei.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens/Continental MSD81**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental MSD87**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental MSS65**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC563 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental MSV70**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC563 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental MSV80**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID201**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH7059 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID202**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC563 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID203**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens/Continental SID204**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC563, SH7059 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID206**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC563 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID208**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797, TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID209**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID211**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1791 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID301**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC561, R7F701xxx (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID305**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens/Continental SID306**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens/Continental SID307**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID309**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens/Continental SID310**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1791 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID321**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC297 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID801**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens/Continental SID803**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC555, MPC563 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID803A**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC562 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID804**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens/Continental SID805**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens/Continental SID806**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: C167 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID807**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC555, MPC5674F, TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental SID807EVO**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens/Continental Simos 10.11**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 10.20**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 10.22**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 12.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 12.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1797 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 16.11**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1791 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 16.21**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1791 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 18.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1791 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 18.10**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1791 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 18.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1791 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 19.2**

- Grenzen: Drittquelle nennt zusätzlich TC297 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC297 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 19.3**

- Grenzen: Drittquelle nennt zusätzlich TC297 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC297 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 19.6**

- Grenzen: Drittquelle nennt zusätzlich TC297 (weicht von der Mehrheit der Plattform ab; nicht übernommen, ungeprüft).
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC297 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 3**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens/Continental Simos 7**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Siemens/Continental Simos 8.2**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 8.3**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 8.4**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens/Continental Simos 8.5**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Klartext-/EPK-Muster vorhanden, an echten Dateien dieser Familie nicht gemessen.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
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

**Transtron TTI**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH7058, SH7059, SH72533 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Valeo V46.13**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: ST10F273, TC1796 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Valeo VD46.1**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72546, ST10F273 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Visteon DCU102**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72544, ST10F276 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Aisin AL1000**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72546 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Aisin AL450**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72549 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Aisin AQ450**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH7059, SH72546 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**GM/Delco T87**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5674F (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**GM/Delco T93**

- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SPC58E, ST10F276, TC277 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Getrag 7DCT300**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH7059, SH72549 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Mercedes-Benz 7G-Tronic**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Mercedes-Benz 9G-Tronic**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**Mercedes-Benz VGS-NAG3**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72560 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Mercedes-Benz VGS4-NAG2**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1767 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**Siemens GS20**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Zwei Signaturen im Abbild (core/profiles); im aktuellen Messbestand keine GS20-Datei.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**ZF 6HP**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC562 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**ZF 8HP Gen3**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC275 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**ZF 8HP45-845RE**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5674F, SH7254x (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**ZF 8HP70**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: MPC5553, SH72549, TC389 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**ZF 8HP75**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72549, SH7254x (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**ZF 8HP90**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH7254x (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**ZF 8HP95**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH7254x (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**ZF 9HP**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur unbekannt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.

**VW-Konzern DL382**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1784 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**VW-Konzern DL501**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766, TC1784 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**VW-Konzern DQ200**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**VW-Konzern DQ200 (MQB)**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**VW-Konzern DQ200G2**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**VW-Konzern DQ250 (MQB)**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Fahrzeug: Volkswagen-Konzern – 6-Gang-DSG DQ250 (02E) (Drittquelle (nicht vom Hersteller): Actronics, TCU DSG 6 DQ250 (02E), https://actronics.co.uk/tcu/dsg-6-dq250-02e)
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**VW-Konzern DQ250E**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**VW-Konzern DQ250F**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**VW-Konzern DQ380**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH72549, TC1797, TC298 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**VW-Konzern DQ381**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH7059, SH72549 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Kein Codeanalysator für diese Architektur; nur Datensätze und Datenmuster.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**VW-Konzern DQ400E**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1784 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**VW-Konzern DQ500**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: TC1766 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Codeanalysator für diese Architektur vorhanden (TriCore experimentell); für diese Familie nicht gemessen.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>

**VW-Konzern DQ500 (MQB)**

- Grenzen: Bezeichnung nach Getriebebaureihe wie in der Drittquelle; Steuergerät, Hardware und Softwarestand sind damit nicht unterschieden.
- Benötigt: Originalabbild (möglichst Vollflash) + passende Hersteller-A2L/DAMOS desselben Softwarestands, möglichst zwei Stände; Herkunft dokumentiert.
- Mikrocontroller: SH7059, SH72549, SPC563M64 (AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text))
- Steuergeräteidentifikation: Kein Kennungsmuster für diese Familie.
- Fahrzeugidentifikation: Die App bestimmt kein Fahrzeug. Aufgeführte Fahrzeuge sind Katalogangaben mit Quelle.
- Codegestützte Erkennung: Architektur nicht eindeutig belegt.
- Kalibrierungsbearbeitung: Bearbeitung über Definition oder geprüfte Funde, zentrale Schreibprüfung (synthetisch aller Schreibwege getestet); unabhängig von der Familie. Keine Flashfreigabe.
- Checksum-Prüfung: Kein Verfahren für diese Familie.
- Checksum-Korrektur: Kein Verfahren für diese Familie.
- Quelle: AutoTuner Compatibility List, Export 28.10.2026 (Drittanbieter-Werkzeugliste; Spaltenzuordnung aus PDF-Text) <https://autotuner.com/cdn/shop/files/compatibility-list.pdf>
