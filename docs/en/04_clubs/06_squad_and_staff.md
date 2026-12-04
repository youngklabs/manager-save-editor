# Club Squad · Staff · Transfers Tabs

> **Where**: **Club** › select a club › **Squad (n)** / **Staff (n)** / **Transfers** tab  
> **Supported versions**: FMM26 / FMM27 (national teams have no Transfers tab; only `Staff moves` is separate)

This document covers the three tabs where you **view, buy, sell, and seat people** from a club.

# 1. Squad tab
![Squad tab](../../images/04_clubs/pc_club_squad.png)

- At the top, `Squad of 40` (number of players).
- **Team chips** (only when lower teams exist): `Man City` · `Man City Reserves`. The players of the checked teams are **merged into one table**, and if two or more teams are chosen a **Team** column appears. For national teams, the senior, U21, and U19 teams of the same country and gender are shown together.
- Default table columns: Name · Position · Age · Nationality · **CA** (the picture is sorted by CA descending) · PA · Contract expires · **Status**. Tap a name for the player detail.
- **Status column**: shows everything that applies from unhappy · Interest · retired · injured · transfer (future contract) · suspended, joined with `·`. `-` if none apply. Unsaved edits are reflected. Condition is not included; turn on the `Condition` column in column settings to see it separately.
- ⚙ **Column settings**: choose from 15 columns (Name is fixed) and reorder. Candidates: name · position · age · nationality · foot · CA · PA · rating · growth rating · contract expiry · weekly wage · status · morale · condition · squad number · market value. Settings are saved in the app.

### Three quick-edit buttons (not on national teams)
| Button | What it does |
|---|---|
| **Extend contracts** | **Contract expiry +1 year** for every player currently shown |
| **Peak condition** | Clears condition · fatigue and injuries (same rule as Quick reset in the player Status tab) |
| **Ideal environment** | Max morale, resolves unhappiness, resolves match-count suspensions |

- They apply **immediately, without a confirm dialog**, to all players shown, and go on the change list as one operation. To cancel, undo them in the change list.
- The result is in the note at the top: `n changed · m not applicable`. Your own manager's contract is not extended.
- The target is the players of **the teams checked in the team chips** (all of them if merged).
- Captain and vice-captain are edited not in this tab but in [Tactics › Captain](07_tactics_drag.md).

# 2. Staff tab
![Staff tab](../../images/04_clubs/pc_club_staff.png)

Each card shows the **post slots**, who sits in them, and the contract expiry.
| Card | Slots |
|---|---|
| MANAGER | Manager 1 (picture: MSE 27, 2026.01.01) |
| COACHES · 4/4 | Assistant manager 1 + Coach 1–3 (or 4) |
| SCOUT | Scout 1–3 (national teams up to 5) |
| PHYSIO | Physio 1– |

- **Extend contracts** at the top right: expiry +1 year for all this club's staff (no confirm dialog). Staff with no contract row and your own manager are counted as `not applicable`.
- **Staff moves**: moves to [Staff moves](#3-2-staff-moves) below. For national teams, the staff assignment button lets you assign or empty all slots: manager, 5 coaches, 3 scouts, 3 medical staff.
- Tap a name in this tab to go to the staff detail. Seating people in slots is done in the Transfers tab.

# 3. Transfers tab
Two buttons at the top: **Player transfers** / **Staff moves**. Every operation is put on the change list with **[Add to changes]** and saved with the top **Save** (undo from the change list).

## 3-1. Player transfers
Three columns: **1. Choose player → 2. Action → 3. Contract/Loan terms**. A toggle above column 1 chooses the direction.
- **Move out a player** (send this club's player away)
- **Sign a player** (sign a player from another club or a free agent)

### (a) Moving out this club's player
![Transfer to another club](../../images/04_clubs/pc_club_transfer_transfer.png)

When you choose a player from `This squad` (type a name in the search box; the list shows a `position · CA` line), the current club, position, CA, wage, and contract expiry are filled in, and you choose an action.

| Action | Column 3 input | Result |
|---|---|---|
| **Transfer to another club** | **Club** (🔍 select) · Job (`Player`) · Weekly (wage) · Contract start · Contract expiry | The player belongs to that club with the new contract terms |
| **Loan out** | **Loan club** · Loan start · Loan end · club and contract stay as `Stays with the parent club` | Send out on loan |
| **Release** | Note: result `Free agent` (no club · free contract) | Release |

![Loan out](../../images/04_clubs/pc_club_transfer_loan.png)
![Release to free agency](../../images/04_clubs/pc_club_transfer_release.png)

- **There is no transfer fee box.** Negotiation scenes with a fee are done in [Offers › Add offer](../05_offers/02_add_offer.md).

### (b) Signing a player
![Sign a player](../../images/04_clubs/pc_club_transfer_sign.png)

Switching to `Sign a player` turns the column 1 list into **Free agents · other club**, and the actions are `Sign for this club` / `Loan in`.
- **Sign for this club**: column 3 contract terms (Club = this club, Job, Weekly, start and expiry dates).
![Loan in](../../images/04_clubs/pc_club_transfer_loanin.png)
- **Loan in**: **Parent club** (original club) · **Borrowing club** (this club) · Loan start · Loan end · **Wage share (this club)** % (wage burden) · `Stays with the parent club`.
- If this club's squad is full (40), a `The squad is full` warning appears and **Add to changes** is disabled. Move one player out first.
- A loan slot limit notice may appear.

## 3-2. Staff moves
![Staff moves](../../images/04_clubs/pc_club_transfer_staff.png)

| Column | Input |
|---|---|
| **1. Choose staff** | People (🔍 person search, **only people holding that role are candidates**) → shows name · current club · roles · current wage · contract expiry |
| **2. Role · Position** | **Role** (Manager/Coach/Scout etc.) · **Position** (assign a slot via `Choose a position`) · this post's capacity `Coaches 4/4` |
| **3. Contract terms** | Club (this club) · Job · Weekly · Contract start · expiry |

- Note: **"Picking an occupied position dismisses that person."** — **if you pick a slot that is occupied, that person is dismissed.**
- Warning: if the target belongs to another club, "Currently at ○○. Hiring will vacate their staff (or manager) slot there." — **hiring vacates the staff (or manager) slot at that club.**
- If you seat a person who holds a player record as coach, manager, or assistant, the contract job is set to **player-staff** (Player-Coach · Player-Manager · Player-Assistant manager). Regular staff get the post's own code.
- Changing **your own manager's** post (unemployed · club · national team · both) uses separate rules from hiring regular staff. Check the target selection and warnings on screen.

## 4. Usage examples
| What you want | How |
|---|---|
| **Send your ace to a rival** | Move out › Transfer to another club › choose Club › Add to changes → Save |
| **Loan out a prospect** | Loan out (start · end dates) |
| A free-agent star to my team | Sign a player › Sign for this club (wage · contract length) |
| Extend contracts for the whole team | Squad › Extend contracts |
| Strengthen the coaching staff | Staff moves › pick a free-agent coach › assign a slot |
| Replace the manager | Staff moves › Role Manager, assign a slot (the current manager is dismissed) |

## 5. Verification level
Transfers, loans, releases, and staff assignment are verified on PC, and some have a game-load check (free-agent release, staff assignment load). Check case by case whether loan and signing terms are exactly the same as the in-game transfer system.
