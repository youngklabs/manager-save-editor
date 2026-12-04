# Club List · Search · Filters · Column Settings · Bulk Edit

> **Where**: left menu **Club**  
> **Supported versions**: FMM26 / FMM27

## 1. List screen
![Club list](../../images/04_clubs/pc_list_clubs.png)

- Left: **Search clubs** (name, short name, code), **FILTERS**, **View scope**.
- Right: a `Result 5,333 clubs` table. Tap a column title to sort (picture: Reputation descending). Top right has **Bulk edit** and ⚙ (column settings).
- Tap a row to open the club detail. Your own club carries a `My club` tag.

### 1-1. View scope — lower teams and women's clubs are hidden by default
| Setting | Default | Effect |
|---|---|---|
| **Show lower teams** | No | Hides **non-first teams** such as reserve · B teams · youth |
| **Show women's clubs** | No | Hides women's clubs |

- While hiding is on, `(lower and women's teams hidden)` is shown above the results.
- If you use the filter conditions `First team` or `Women's club` directly, **that condition takes priority** and nothing is hidden here.
- If you cannot find a reserve team, first set Show lower teams to `Yes`.

## 2. Default columns and column settings
Default columns: Club (fixed) · Type · Nation · League · Reputation · Players · Avg CA · Avg PA · Avg rating.

![Column settings](../../images/04_clubs/pc_list_clubs_columns.png)

- Tap ⚙ to open the **Edit displayed columns** window. Tabs on top: **Basic information · Size & facilities · Finances · Squad & staff · Tactics · Board & relations**. Tick to turn columns on; in **Displayed column order** on the right, use ▲▼ to reorder and ✕ to remove.
- **Preview** below shows the column layout, **Restore defaults** resets, **Apply** commits.
- Settings are saved in the app.

## 3. Filters
**Add filter** opens the item picker (category tabs · search box).

![Club filter item picker](../../images/04_clubs/pc_filter_ent_clubs_picker.png)

There are 6 categories and 47 items. Condition combining (AND/OR) is the same as [player filters](../02_players/02_filter_and_or.md).

| Category | Items |
|---|---|
| **Basic information** | Name · Type (first/reserve/…/national team) · Nation · Based nation · League · Last season league · League position · Parent team · Number of lower teams · Women's club · First team (not a lower team) · My club |
| **Size · facilities** | Reputation · Training facilities · Youth facilities · Average/Min/Max attendance · Home stadium · Capacity · Expansion capacity |
| **Finances** | Transfer budget · Regulation limit · Revenue reflection rate · Current regulated spending · Remaining limit · Regulation status · Wage total · Top wage |
| **Squad · staff** | Number of players · Avg CA/PA/rating/age · Injured · unhappy · suspended players · Number of staff · Manager · Captain · Vice-captain |
| **Tactics** | Formation |
| **Board · relations** | Board's manager rating · Rival clubs (count) · Sister clubs (count) |

(In the English UI the same items appear with English names.) Items the save could not read are disabled.

**Filter examples**
| What you want | Conditions |
|---|---|
| **English first teams with reputation 8,000 or more** | Nation is England + First team Yes + Reputation at least 8000 |
| **Clubs with a large transfer budget** | Transfer budget at least `the amount you want` (enter in the currency set in Settings) |
| Clubs with weak training facilities | Training facilities at most `8` |
| **Clubs with no regulation room left** | Remaining limit at most `0` |
| Reserve and youth teams of my club | View scope Show lower teams `Yes` + Parent team includes `My club` |
| Sort teams by high average CA | Turn on Avg CA in column settings and click the column title |
| Only the women's clubs of a league | Women's club `Yes` |

## 4. Bulk edit
![Club bulk edit](../../images/04_clubs/pc_list_clubs_bulk.png)

The **whole** current list is the target (`Targets - whole current list, 30 clubs (fixed)`). If the result is 0 the button is off. Set the targets with filters first.

### 4-1. Quick buttons (check-style fast actions)
| Group | Items |
|---|---|
| Contract | Player contracts +1 / +3 / +5 yr · Staff contracts +1 / +3 / +5 yr (only one can be on for the player side and one for the staff side) |
| Status | **Peak condition** · **Ideal environment** |

- Batch commands apply to **everyone belonging to the target clubs**. People with no contract or status value, and **your own manager, are skipped**.

### 4-2. Edit items (+ Add item)
| Item | Method | Range | Reason for "not possible" |
|---|---|---|---|
| Reputation | Set · Change · Change by % | 0–10,000 | |
| Training · Youth facilities | Set · Change · % | 0–20 | |
| Average · Min · Max attendance | Set · Change · % | 0–65,535 | |
| Transfer budget · Regulation limit | Set · Change · % (enter in the display currency) | 0 or more | No finance info |
| Board's manager rating | Set · Change | −20–20 | No finance info |
| Revenue reflection rate | 50% · 100% | | No finance info |
| Formation | 21 options | | No tactics table |
| Home stadium | Pick a stadium | | |
| Rival clubs | Add · Remove · Clear all | 10 clubs | The club itself, full |
| Sister clubs | Add · Remove · Clear all (the other club too) | 40 clubs | The club itself, national team, full on either side |

For numeric items you can set the method, value, **lower limit and upper limit**, so you can keep the result of a change from going outside that range.

### 4-3. Preview and apply
1. **Preview**: number of changed · unchanged · **not possible** clubs, number of clubs changed together (sister clubs etc.), stadium-sharing notice, and a line per club (not possible on top, up to 200 lines).
2. If there are not-possible clubs, you must tick **"Proceed without the n not-possible clubs"** before **Apply changes** turns on. On apply, the plan is rebuilt for the targets without those clubs.
3. After a confirm dialog, **Save and apply**: **overwrites the original file** and reopens it. **Once saving starts it cannot be canceled.**

**Usage examples**
| What you want | How |
|---|---|
| **Double the transfer budget of every club in a league** | Filter `League` is → Transfer budget change by % `+100%` |
| Peak condition for everyone in my club's family | Filter `Parent team` includes `My club` → Peak condition |
| **Assign rivals to all league clubs** | Add rival clubs (watch the 10-club limit) |
| Raise facilities of lower-league clubs | Filter + set Training · Youth facilities `15` |

## 5. Verification level
Verified on PC (planning for 5,333 clubs about 1.9 s · apply about 0.6 s; save time not measured). Club swapping is not done in the list but in the **Competition › Clubs** screen ([Competition club swap](../07_competitions/02_club_swap.md)).
