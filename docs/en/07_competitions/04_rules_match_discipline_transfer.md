# Competition Rules Tab ①: Match & Format · Discipline · Transfer & Registration Windows

> **Where**: **Competition** › select a competition › **Rules** tab › the first three of the 5 sub-tabs at the top  
> **Supported**: FMM27 (some competitions lack rule items, so the card shows only a note)

## 0. Know this first
Inside the Rules tab there are 5 sub-tabs: **Match & format · Discipline · Transfer & reg. windows · Foreign & squad · Permit, contract & FFP**. This page covers the first three; the other two are in [Rules ②](05_rules_foreign_loan_visa.md).

- Cards with the green note `National rules shared across all Men competitions in <nation>.` are **national rules shared by all men's competitions of that nation.** Editing one in a competition applies identically to the nation's other competitions. The values are the same as in [Nation › Rules](../06_nations/02_nation_rules_sync.md).
- All values take effect only after **Save**.

## 1. Match & format
![Match & format](../../images/07_competitions/pc_comp_rules_match.png)

| Card | Item | Editing | Description · example |
|---|---|---|---|
| **POINTS RULES** | Points for a win / draw | `[− 3 +]` · `[− 1 +]` (0–10) | Win and draw points. The **same value** is used for all rule variants of this competition and the copy of the season in progress. Example: the old `2 / 1` system |
| **VIDEO ASSISTANT REFEREE (VAR)** | VAR | Choose **Enabled / Disabled** | Whether video review is used |
| **SUBSTITUTION RULES** | Substitutions | Choose a rule | For example `5 from 9 subs (max 3…`: a rule that bundles **bench size · substitutions allowed · limit on substitution opportunities** (the text is cut on screen, so the ending could not be confirmed) |
| **COMPETITION FORMAT** | Competition format · Teams · Rounds | **Read** | `League · 20 teams · 2 rounds` (home and away). The format itself cannot be changed |
| Extra time / shootout card | What happens on a draw | Toggles | Extra time · penalty shootout · away goals. Leagues have no such value, so it **does not appear in the picture above (a league)** and shows in cup-format competitions (its English card title was not confirmed here) |

**Examples**
| Goal | How |
|---|---|
| League with **2 points for a win** | Points for a win `2` → Save |
| Turn VAR off in one league | VAR **Disabled** (for several, use [competition bulk edit](01_comp_search_info_bulk.md)) |
| A cup with **no draws** | Turn on extra time and shootout |

## 2. Discipline
![Discipline](../../images/07_competitions/pc_comp_rules_disc.png)

It has two cards.

### 2-1. COMPETITION DISCIPLINE SETTINGS — which discipline rule this competition uses
In **Active discipline rule** you choose the **bundle of discipline rules to apply** to this competition (in the picture: `League`). Press 🔍 to choose from the list. Several competitions share a rule bundle, so the moment you choose, that bundle's suspension lengths apply to this competition.

### 2-2. NATIONAL DISCIPLINARY RULES — suspension lengths per rule bundle
These are national rules shared by all of the nation's competitions, and the bundle in use carries **`Active in this competition`.**

| Bundle (example) | Item | Value |
|---|---|---|
| **League · Active in this competition** | Yellow card ban at **5 / 10 / 15** cards (matches) | 1 / 2 / 3 matches |
| 〃 | Direct red card suspension (matches) | 1 match |
| Disciplinary rules 2 / 3 | The same 4 items | Alternative bundles |
| **EFL Trophy** | Yellow card ban at **2 / 4** cards · direct red | 1 / 2 matches · 1 match |
| **League Cup (Carabao Cup)** | Yellow card suspension · direct red | 1 each |
| **FA Cup / FA Trophy** | Yellow card suspension · direct red | 1 each |

**Examples**
| Goal | How |
|---|---|
| **Stricter accumulated-yellow bans** | In the League bundle raise the 5-card ban `1 → 2` |
| A 3-match ban for red cards | Direct red card suspension `3` |
| Remove the ban for a single yellow in a cup | Yellow card suspension `0` in that cup's bundle |

**Verification level**: the Premier League defaults (5/10/15 cards · 1/2/3 matches) were confirmed to match the game's rules screen.

## 3. Transfer & reg. windows
![Transfer & reg. windows](../../images/07_competitions/pc_comp_rules_win.png)

Three cards, with rows **split by division tier (Tier).**

| Card | Example row titles | Items |
|---|---|---|
| **TRANSFER WINDOWS** | `Summer Transfer windows · Tier 1 ~ Tier 4 · 6/15 ~ 9/1` · `Winter … · Tier 1 · 1/1 ~ 2/1` · `Summer … · Tier 5 ~ Tier 6 · 6/14 ~ 3/29` | **Allowed transfer types** (choose) · Start month · Start day · End month · End day |
| **SQUAD REGISTRATION WINDOW** | `First half Squad registration window · Tier 1 · 8/5 ~ 6/2` … | Start and end month/day |
| **MID-SEASON REGISTRATION WINDOW** | `Winter Mid-season registration window · Tier 1 · 1/1 ~ 1/1` | Start and end month/day |

- **Tier** is the league level (top division = Tier 1). A row title such as `Tier 1 ~ Tier 4` means the leagues in that range **share the same window.**
- Months are 1–12, days 1–31; raise and lower with `[− +]`.
- The **Transfer window** is the period in which transfer offers and contracts are possible, the **Squad registration window** is when players are registered for the competition, and the **Mid-season registration window** is when extra registration is possible during the season.

**Examples**
| Goal | How |
|---|---|
| **Extend the summer window to the end of September** | End month `9`, End day `30` of Summer · Tier 1~4 |
| **The whole of January as the winter window** | Winter · Start `1/1`, End `1/31` |
| Make the window effectively always open | Start `1/1`, End `12/31` |

**Verification level**: the Premier League 6/15–9/1 window matches the game screen. Back up before large changes.
