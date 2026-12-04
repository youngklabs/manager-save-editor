# Overview: Save Summary and Loaded Data

> **Where**: Left menu **Overview** — the first screen after opening a save  
> **Supported**: FMM26 / FMM27 · **read-only**

## 1. The screen
![Overview](../../images/01_overview/pc_overview.png)

Four cards on top and a row of 7 cells under **LOADED DATA**. There is nothing to edit here; it is for checking "did I open the right save?".

## 2. Top cards
| Card | Shows | Tap to |
|---|---|---|
| **Game date** | The in-game date of the save (for example `2026-8-22`) | — |
| **Manager** | My manager's name · nationality · club (for example `MSE 27 · South Korea · 맨체스터 시티`) | — (for manager detail see §4) |
| **My club** | My club logo · name · country · **players · staff** (for example `England · 40 players · 10 staff`) | Go to **my club detail** |
| **My national team** | The national team I manage · country · players · staff | Go to the **national team detail** |

- If you manage no club or national team, that card is empty or shows `-`. To change jobs see [Job change](03_manager_job_change.md).
- The middle of the top bar always shows **my club · game date** like `맨 시티 · 2026.08.22`. The date format follows [Settings](../08_settings/01_display_and_units.md).

## 3. LOADED DATA — size of the save
| Cell | Meaning (example value) |
|---|---|
| **People** | Everyone in the save (players, staff, referees) (47,738) |
| **Clubs** | Clubs, including reserve, youth and national teams (9,727) |
| **Competitions** | Competitions (1,701) |
| **Nations** | Nations (251) |
| **Continents** | Continents (7) |
| **Stadiums** | Stadiums (12,509) |
| **Languages** | Languages (126) |

These numbers show **whether the save was read completely.** If a value is 0 or abnormally small, the save may be damaged or an unsupported format. With the same game version the values are almost the same for every save.

## 4. Examples
| Goal | How |
|---|---|
| **Confirm it is the right save** | Game date and My club match the moment you exported |
| Jump to my club | Tap the My club card |
| Edit my manager | [My manager profile](02_my_manager_profile.md) |
| Doubt that the save loaded | Check that People and Clubs are in the tens of thousands / thousands |

## 5. Verification level
Checked on PC; the values are read from the loaded save (the examples above are from a test save).
