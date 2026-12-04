# Competitions: List · Search · Filters · Bulk Edit · Info Tab · Players/Clubs Tabs

> **Where**: Left menu **Competition**  
> **Supported**: FMM26 / FMM27

## 1. The competition list
![Competition list](../../images/07_competitions/pc_list_comps.png)

- Left: **Search competitions** (name, abbreviation, code) and **FILTERS**. Right: `Result 1,701 competitions`. Click a column title to sort (in the picture: clubs descending).
- Default columns: **Competition** (women's competitions show `[Women]`) · **Kind** · **Nation** · **Reputation** · **Clubs** · **Avg CA / Avg PA / Avg rating**.
- Top right: **Bulk edit** (when there is at least one result) · ⚙ (column settings).

### Filters
![Competition filter items](../../images/07_competitions/pc_filter_ent_comps_picker.png)

You can filter by competition kind, nation, confederation, reputation, number of clubs, average ability, rule values and more (combining rules: [filter AND/OR](../02_players/02_filter_and_or.md)).
| Goal | How |
|---|---|
| Only one country's top division | Nation equals + Kind equals `Top division` |
| High-reputation competitions | Competition reputation at least `150` |
| Competitions with many clubs | Sort by the `Clubs` column title |

## 2. Competition bulk edit
![Competition bulk edit](../../images/07_competitions/pc_bulk_ent_comps.png)

`Targets - whole current list, N competitions`. The empty state says `Add items to edit.` You choose in **two steps**: pick the item → set the value. The preview shows `N changes planned` and, per competition, `name · item / before → after`; if nothing changes it says there are no changes.

| Edit item | Method |
|---|---|
| Rules › **VAR (video review)** | Enabled / Disabled |
| Rules › **Substitution rules** | Choose a rule |
| Rules › **Win points / Draw points** | Set · adjust |
| Size › **Competition reputation** | Set · adjust (0–200) |

- Competitions that **do not have the rule are skipped.**
- Apply = save (the same flow as player bulk edit).
- **Examples**: to turn off VAR in every league in the world, whole list (no filter) → VAR `Disabled`. To change points in one country's league only, filter by nation and then `Win points = 2`.

## 3. Competition detail header
Trophy icon · competition name · subtitle (`abbreviation · code · kind · nation · gender · Competition # number`). Tabs: **Info · Clubs (n) · Players (n) · Rules · Prize money · Season** (competitions without data may lack some of Rules · Prize money · Season).

## 4. Info tab
![Competition Info tab](../../images/07_competitions/pc_comp_info.png)

| Card | Items | Editing |
|---|---|---|
| **BASIC INFO** | Name · Abbreviation · Code · **Kind** (`Top division` etc.) · Women's competition · Nation · **Confederation** · Parent competition · **Video review (VAR) default** · Competition colour 1/2 | **Read-only** (editing name, abbreviation and code is not supported) |
| **REPUTATION · LEVEL** | **Competition reputation** `[− 189 +]` (0–200) · Division level (`Tier 1`) | Reputation only |
| **LAST SEASON 2025/26 TABLE** | Positions 1–3 | Read |
| **LEAGUE PYRAMID** | League tiers of the same country (`Tier 1 프리미어 리그 20◀`, Tier 2 챔피언십 24 …). The right number = number of clubs, ◀ = the competition you are viewing | Read |
| Qualified clubs | Club · year · entry round number (up to 200 rows) | Read (only competitions with a qualification list) |

**Competition reputation** is a status value of the competition used for list sorting and bulk edit. Its exact in-game effect has not been checked.

## 5. Clubs tab
![Competition Clubs tab](../../images/07_competitions/pc_comp_clubs_view.png)

A table of member clubs (Club · Type · Nation · Reputation · Players · Stadium). The green **Club swap** button at the top right leads to [Club swap](02_club_swap.md).

## 6. Players tab
Shows all players of the member clubs in one table (for example 756 in the Premier League). You can choose columns and sort, and clicking a name opens the player detail.

## 7. Verification level
Display, bulk edit and reputation editing were verified on PC.
