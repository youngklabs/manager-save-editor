# Change My Manager's Job (Unemployed · Club · National Team · Both)

> **Where**: **Club** › open the club you want (or currently manage) › **Transfer** tab › the **Become manager / Resign as manager** button under **Staff moves** (for a national team, the same button on the national-team screen)  
> **Supported**: FMM26 / FMM27 (only for my own manager; for other people use [Staff moves](../04_clubs/06_squad_and_staff.md))

## 1. What it does
It changes **the post my manager holds** in the save. From unemployed you can take a club or national team, move to another club, hold both a club and a national team, or resign and become unemployed. The game only opens a save when several places agree (the club in the header, the club's manager slot, the inbox, event links and tables), so the editor fixes them **together and consistently.** Simply renaming a person as in an ordinary staff hire would not work.

## 2. Possible transitions
| Now | What you can do |
|---|---|
| **Unemployed** | Take a club / take a national team |
| **Club manager** | Move to another club / add a national team / resign (unemployed) |
| **National-team manager** | Move to another national team / add a club / resign (unemployed) |
| **Club + national team** | Change club · change national team · resign from one · resign from both |

## 3. Walkthrough
### Step 1. Open the club's Transfer tab
Open the club you want to manage (for a national team, that team's screen) and go to **Staff moves** on the **Transfer** tab. If I am not the manager there, a **Become manager** button is on the right; if I already am, **Resign as manager**.

![Staff moves](../../images/04_clubs/pc_club_transfer_staff.png)

### Step 2. Read the confirmation
The confirmation window lists **what will change**.
- `Become <club> manager` / `Resign as <club> manager`
- `My role: <current job> → <new job>`
- If the club has a manager now: "Current manager leaving, becomes unemployed" — **the existing manager leaves the post and becomes unemployed.**
- If I already manage another club: a note that that club's post is resigned; for national teams, a note about the team being left

Press **OK** and it is recorded in the change list as `My role change`.

### Step 3. Save
Top **Save** → [Review changes](../00_getting_started/03_edit_and_review.md) → **Save to original**. If that club's manager slot is already being changed by a job change you get "Undo it in the change list first" (undo it in the change list first).

### Step 4. Check in the game
Import the edited file and load the **newly created slot** ([Import](../00_getting_started/05_import_fmm27.md)). You should start as manager of the club or national team you set.

## 4. Examples
| Goal | How |
|---|---|
| **Take a club in a save that started unemployed** | That club's Transfer › Staff moves › **Become manager** |
| Manage a club and **also the national team** | **Become manager** on the national-team screen (the club post stays) |
| Leave the club and be unemployed | **Resign as manager** at the current club |
| Move to another club | Become manager at the new club (the old club post is resigned) |

## 5. Notes
- This changes several internal structures, so **back up the original `.fms` before applying.**
- The **existing manager** of the club I take becomes unemployed.
- My own manager is excluded from the People choice of the ordinary Staff moves screen. **My job is changed only with this button.**
- Contract values such as wage and expiry are edited separately on the [Contract tab](../03_staff/05_contract_transfer_nt.md).

## 6. Verification level
This feature was built after analyzing why saves failed to load, and **some transitions were loaded in the game on a phone.** Not every combination (for example every dual-post case) was verified in the game.
