# Staff Contract Tab: Club · Club Job · National Team · Wages

> **Where**: **Staff** › select a staff member › **Contract** tab  
> **Supported versions**: FMM26 / FMM27

## 1. Know this first — "affiliation" is based on the post slots
A staff member's affiliation and job are decided by **the club's post slots** (manager slot · staff slots · national-team slots), not by the contract table. So even if the contract table lists a club, someone who does not sit in any slot of that club shows as **`Free agent`**.

| Slot position | Club job shown |
|---|---|
| Manager slot | Manager |
| Staff slot 0 | Assistant manager |
| Staff slots 1–4 | Coach |
| Staff slots 5–7 | Scout |
| Staff slots 8–10 | Medical staff |
| In both manager slot and a staff slot | Treated as one manager |
| Player in a slot with dual code 3 · 17 · 21 | Player-Coach · Player-Manager · Player-Assistant manager |

## 2. Layout
![Contract tab of a club coach](../../images/03_staff/pc_staff_coach_contract.png)

| Card | Items | Editable |
|---|---|---|
| **CLUB · PERIOD** | **Club** (affiliated club · tap to open the club) · **Club job** · **Joined** (join date) · **Contract start** · **Contract expiry** | Only the expiry date (calendar) |
| **NATIONAL TEAM** | **National team** (affiliated national team) · **National team job** | Read-only |
| **WAGES** | **Weekly** wage, with an easy-to-read conversion next to it (`₩37.52K / wk`) | Editable |

- The tag on the wage card title (`KOREAN WON · WEEKLY WAGE`) is the currency and wage period chosen in Settings ([Settings › Display and units](../08_settings/01_display_and_units.md)).
- **National team job** never gets the "player-" prefix (decided only by the national-team slot position: manager/coach/scout/medical staff).

## 3. Situations
### 3-1. Staff who only work for a national team
![Contract tab of a national-team scout](../../images/03_staff/pc_staff_ntonly_contract.png)

If the person is not in a club slot but is in a national-team slot, Club is `Free agent`, **National team** shows the flag and country name, and National team job shows e.g. `Scout`. The header band uses the **national-team color** and reads like `(Spain National team)`. If someone works for both a club and a national team, the club takes priority.

### 3-2. Free agent who still has a contract row
![Contract tab of a free-agent staff member](../../images/03_staff/pc_staff_free_contract.png)

Even when Club · Club job · National team are all `Free agent`, **the contract row (join date · contract start/expiry · wage) is still shown and editable** (picture: expiry 2027-06-30, weekly wage ₩37.52K). With no post, only the affiliation looks empty.

### 3-3. Your own manager
![Own manager's Contract tab](../../images/03_staff/pc_staff_manager_contract.png)

For the user, Club job is `Manager (you)`, and a warning appears if the wage is 0: "If the wage is 0, the game shows value "Free" and contract expiry "-". Enter the wage and the expiry date together." — **enter the wage and the expiry date together**. If only one is filled, the game shows `Free` / `-`.
Changing your manager's **post itself** (unemployed · club · national team · both) is not done in this tab but with the job-change feature in the [club › Transfer tab](../04_clubs/06_squad_and_staff.md).

### 3-4. Referees
![Referee's Contract tab](../../images/03_staff/pc_staff_referee_contract.png)

Referees have no contract. Club and national team are `Free agent`, dates are `-`, and the wage card shows only the notice "Referees have no contract."

## 4. What you cannot do here, and where to do it
| What you want | Where |
|---|---|
| **Move a staff member to another club** / seat them in a post | Club detail › **Transfer** tab › staff moves. Only people who hold a role appear as candidates |
| Assign as **national-team staff** | Same place (national-team staff assignment). You can also check it in the team setup on the nation screen |
| Change one person's roles | The role card in the [Personal tab](04_profile_and_roles.md) |
| Extend contracts for many people | [Staff bulk edit](02_bulk_edit.md) `+1/+3/+5 yr extension` |

## 5. Examples
| What you want | How |
|---|---|
| **Renew** a coach | Set Contract expiry to a date 3 years ahead, and raise Weekly if needed |
| Clean up staff with a **wage of 0** | Enter Weekly and Contract expiry **together** |
| Make a staff member with an expired contract behave like a free agent | Put the expiry in the past (the contract may be treated as expired when the game advances) |

## 6. Verification level
Viewing and editing the wage and expiry date are verified on PC. Staff moves and national-team assignment follow the verification level of the club documents. Check case by case whether values hold in the game.
