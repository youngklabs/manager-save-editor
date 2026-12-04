# Club Info Tab: Header · Name · League · Reputation · Facilities · Attendance · Lower Teams

> **Where**: **Club** › select a club › **Info** tab (the first tab)  
> **Supported versions**: FMM26 / FMM27

## 1. The common header of the detail screen
![Club Info tab, full](../../images/04_clubs/pc_club_info_tall.png)

The header is the same in every tab.
- Logo · **club name (short name, code)** · **Reputation / Players / Avg CA** boxes on the right.
- **Chips for other teams of the same family** (picture: `Man City Reserves`). Tapping one moves to that team, staying on the same tab. A lower team without its own logo uses the first team's logo.
- Bottom line: nation · league · stadium · manager.
- Tabs (regular club): **Info · Finances · Squad (n) · Staff (n) · Tactics · Dynamics · Transfers · Board · Relations · Colours · Kits**. National teams have no Finances, Dynamics, Transfers, or Board, and get a **squad swap** tab instead.

## 2. Cards (3 columns)
### Column 1 — CLUB LOGO · BASIC INFO
| Item | Editable | Description |
|---|---|---|
| **Club logo** | Add / Edit / Delete | Use after linking FMF graphics (a notice if not linked). National teams are fixed to the flag |
| **Full name · Short name · Abbreviation** | Edit | Official name · short name · abbreviation. Possible for all clubs (except national teams). Note: **the reserve team's name follows as "new name Reserves"** |
| **Code** | Read-only | Club code (e.g. `MCI`). Write is blocked because many related values depend on it |
| **Nation · Based nation** | Read-only | Nation · based nation |
| **Club ID · UID** | Read-only | Two different numbers |
| **Type** | Read-only | e.g. `Regular club · First team · Men` |

### Column 2 — LEAGUE · REPUTATION · FACILITIES · ATTENDANCE
| Item | Editable | Description |
|---|---|---|
| **League · Last season league** | Read-only | Current · last season league. To change the league use [Competition › Club swap](../07_competitions/02_club_swap.md) |
| **League position · Other division · position** | Read-only | League position and other-division info |
| **Reputation (0–10,000)** | Edit | Club reputation |
| **Training** | Edit | Training facilities 0–20 (the tag beside it is the grade name, picture: `State of the art`) |
| **Youth (0–20)** | Edit | Youth facilities (picture: `Top`) |
| **Attendance Average / Minimum / Maximum** | Edit | Average · min · max attendance (0–65,535) |

### Column 3 — HOME STADIUM · PARENT / RESERVE TEAM
| Item | Editable | Description |
|---|---|---|
| **Stadium** | Select | Pick from the stadium list. The ↗ icon on the right opens the [stadium popup](03_stadium_popup.md) |
| **Name · Capacity · Expansion capacity** | Edit | The stadium's own values |
| **Parent team · Main reserve team · Reserve teams** | Read-only | Parent team and the list of lower teams (tap to move) |

## 3. Lower team (reserve · B team) screen
![Lower team Info tab](../../images/04_clubs/pc_club_info_sub.png)

A lower team uses the same frame, but may have **no stadium** (`Stadium: None`, gray ↗), and the header chip points to the first team (`Man City`). The number of players and average CA are the lower team's own values (picture: 11 players / 93).

## 4. Usage examples
| What you want | How |
|---|---|
| **Turn a weak club into a strong one** | Reputation 9,000 or more + Training 20 + Youth 20 (the effect has not been checked directly in the game) |
| Make attendance fit the stadium | Raise Attendance Average to no more than the stadium Capacity |
| Localize a club name | Enter Full / Short name (the reserve team name follows automatically) |
| Change the home stadium | Select the Stadium, then edit capacity in the popup if needed |
| Same facility grade for many clubs | [Bulk edit](01_search_filter_bulk.md) training · youth facilities |

## 5. Verification level
Editing basic info, reputation, facilities, and attendance is verified on PC. Editing the code and changing/adding parent or lower teams are **not supported** because the analysis of related values is incomplete. The effect of facility and reputation values on in-game results has not been checked directly.
