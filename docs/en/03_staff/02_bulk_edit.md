# Staff Bulk Edit

> **Where**: **Staff** › **Bulk edit** at the right of the result line  
> **Supported**: FMM27 (target items depend on the records the save has)

## 1. What it does
It applies the same edit at once to **everyone currently shown** in the staff list (staff + referees). Examples: +1 year contract for my club's whole coaching staff, CA 160 for all managers, the international-referee flag for all referees.

![Staff bulk edit sheet](../../images/03_staff/pc_bulk_staff_sheet.png)

- **The target is fixed to "the whole current list"** (in the sheet above: `Targets - whole current list, 31 player(s) (fixed)`). There is no target-role row, so **narrow the targets with filters first** and then open the sheet. With 0 results the button is disabled.
- Items run **one after another from top to bottom on the not-yet-saved current values.**
- **Important: as with player bulk edit, pressing Apply changes saves to the file immediately** (it is not a flow where you press Save later). Keep a backup of the original first if needed.

## 2. Sheet layout
| Area | Description |
|---|---|
| **Quick buttons** | Contract `+1 yr / +3 yr / +5 yr extension`, Age `−1 yr / −3 yr / −5 yr` |
| **Edit items** | Add edit items with `+ Add item`. For each, enter the method (set / adjust) and value |
| **Cancel / Preview / Apply changes** | Cancel / preview / apply |

Order: build the items → check the number of targets, before/after examples and errors with **Preview** → if there is no problem, **Apply changes**.

## 3. What you can edit
| Category | Items | Method |
|---|---|---|
| Personal | Date of birth, age (adjusts the birth date), other nationalities, caps/goals for senior and U21, international retirement, language proficiency | Date · adjust · set · add/delete |
| Attributes › Personality | 8 personality values | Adjust · set (1–20) |
| Attributes › Manager | CA, PA, 3 Reputation values, Formation | Adjust · set / choose |
| Attributes › Coach | Specialism, Badge (aptitude is computed from PA, so excluded) | Choose |
| Attributes › Scout · Medical | Specialism, Badge, Aptitude | Choose |
| Attributes › Referee | CA, PA, Reputation, 6 attributes, international-referee flag, grade | Adjust · set / Yes-No / choose |
| Contract | Contract expiry, Wage | Date · amount |
| Relations | Liked/disliked clubs · people | Add · delete |

**Not available**: adding/removing/converting roles (one person at a time on the staff detail Personal tab), job assignment (club › Transfer tab), **coach preferred moves** (a computed value rather than a stored one, so not a direct target; changing a coach's Specialism or Badge changes the result automatically).

## 4. The "cannot" rule — when people without the role record are mixed in
Items have a **role they belong to** (for example `CA (Manager)` → the manager record).

- If **even one person** among the targets has **no** record of that role, that item becomes an **error (cannot)** in the preview and **Apply changes is disabled.** A `… no record` reason is shown per person.
- Someone who is both manager and coach passes only the items of those roles. If you combine items of two different roles, **every target must have both roles.**
- If people without a contract (referees, staff without a contract row) are mixed in, contract extension, wage and expiry items are errors. Narrow with filters.

**Order to fix it**: first set the role (`Role` contains `Coach` etc.) and contract conditions in the filter to fit the targets → then open bulk edit.

## 5. Examples
| Goal | How |
|---|---|
| **+3 years contract for my club's whole coaching staff** | Filter `Club` contains `my club` → Bulk edit › Quick button `+3 yr extension` |
| **CA 160 or more for all managers** | Filter `Role` contains `Manager` → item `CA (Manager)` adjust → set `160` (enter PA the same way if needed) |
| All free-agent scouts to Gold badge | Filter `Role` exact `Scout` + `Club job` equals `Free agent` → `Badge (Scout)` set `Gold` |
| Every referee international | Filter `Role` contains `Referee` → `International referee` Yes |
| Make all veteran coaches 5 years younger | Filter → Quick button `Age −5 yr` (birth dates move by 5 years) |
| Stabilize AI managers by raising personality | Filter → `+3` on each personality item |

## 6. Good to know
- In the preview, a value outside its range (1–20, 0–10,000 etc.) is an error. When an adjusted result exceeds the range, some people may be clamped to the same value by the upper/lower limit, so check the preview examples.
- The age item **moves the birth date.** Values other than the chosen items are not changed.
- Verification level: PC verified (manager CA and current reputation, coach badge, referee CA, international referee and personality were planned → saved → reopened and compared). **There is no game-load verification.**
