# Status Tab: Condition · Morale · Injury · Unhappiness · Suspensions · Retirement · Interested Clubs · Quick Reset

> **Where**: **Players** › select a player › **Status** tab  
> **Supported versions**: FMM27 (for saves that cannot read status information, each card shows the note "Information could not be found in this save")

## 1. What you can do in this tab
See and edit the player's **physical and mental state** on one screen.

- Edit condition · fatigue · morale
- Add / clear injuries / edit days remaining
- Add / clear unhappiness
- Edit suspensions and accumulated bookings
- Create / cancel / change the date of a retirement announcement
- Edit the clubs showing interest in this player
- **Quick reset**: tidy up condition/injury, morale/unhappiness/suspensions in one go

![Status tab](../../images/02_players/pc_status.png)

It has a 3-column layout: **column 1 CONDITION & MORALE + INJURY / column 2 COMPLAINTS + SUSPENSIONS · BOOKINGS + INTERESTED CLUBS / column 3 RETIRING + QUICK RESET**. Every card is always shown, with `None` or a note + add button even if empty.

## 2. CONDITION & MORALE
| Item | Editable | Description |
|---|---|---|
| **Condition** | Read-only | Stamina % (composite condition value) |
| **Game status text** | Read-only | The status text the game shows (Match Fit · Lacking Match Practice · Unfit etc.). Calculated automatically from the values |
| **Condition 1 % / Condition 2 %** | Edit | The two stored condition values |
| **Fatigue (−1500 to 1500)** | Edit | Fatigue |
| **Morale (1–20)** | Edit | Morale |

**Example**: to use a player who is out of form, set Condition 1 and 2 to 100 and Fatigue near 0 → Game status text changes to `Match Fit`. Morale's maximum is 20.

> Inside the game, morale detail has a separate calculation, so even if you raise it here the game may readjust it.

## 3. INJURY
- When **none**: `Injury  None` + an **Add injury** button. → [Add injury popup](13_injury_unhappy_discipline.md)
- When **injured**, the card changes into the rows below.

![An injured player](../../images/02_players/pc_status_injured.png)

| Row | Description |
|---|---|
| **Injury type** | Injury type (e.g. damaged shoulder, sprained ankle). About 83 kinds. The labels are estimates |
| **Body part** | Body part |
| **Start date** | Start date |
| **Total days out** | Total days out (e.g. 27 day(s)) |
| **Days remaining** | **Editable**. `[− N +]` — at save, total days out is recalculated as elapsed days + N (range 1–2000) |
| **Stage** | Progress stage (in rehab etc.). Calculated automatically from the days remaining |
| **Same-type count** | Number of injuries of the same type |
| **Clear injury** | Clear the injury |

- A note "During rehab, stamina is limited to a maximum of 90%" is attached, and `Game status text` then shows "Unfit" etc.
- A "recent injury type" row is added only when there is a past injury.
- **CA drop during injury** is neither shown nor edited because its meaning is not confirmed.

## 4. COMPLAINTS
- If there is no unhappiness: `Complaint flags  None` and an **Add complaint** button.
- If there is, **a named row per complaint item** appears (e.g. "Mindful of media/fans  On  [Cleared]"). Items with a name have a **Cleared** button on each row, and items whose name is not yet decoded are read-only as `Complaint bit #number  On (read-only)`.
- Below are **Clear complaints** (clear all) and **Add complaint**. For a player with no contract, **Add complaint** is disabled.
- The names are descriptions based on game text (43 kinds), and some include estimates.

![A player with complaints](../../images/02_players/pc_status_unhappy.png)

## 5. SUSPENSIONS · BOOKINGS
- If there are no suspensions or bookings: `None` + **Add booking** / **Add suspension** buttons.
- If there is a suspension, each row is `competition name  [− matches left +]  Delete`, and a date-type suspension is "suspended until date" (read-only, delete only). Accumulated bookings are `competition name  [− card count +] cards`.
- The competition name is attached by the scope of the suspension item itself (`UEFA Super Cup`, `France domestic competitions`, `European competitions`, and `Other competitions` if the kind is unknown).
- **Add suspension / Add booking** use a popup to choose the competition and the number of matches (card count). → [Add suspension · booking popups](13_injury_unhappy_discipline.md)

## 6. INTERESTED CLUBS
Edit up to 6 clubs showing interest in this player (**Add club** / delete per row / **Clear all**). It is information that affects the tendency of AI clubs to sign this player. In saves where the value cache table could not be read, only a single `None` line is shown.

## 7. RETIRING
| State | Screen |
|---|---|
| **No retirement schedule** | A **Create retirement announcement** button — creates a retirement announcement to start the retirement schedule |
| **Retirement planned (not announced)** | **Announcement date / Retirement date** calendars, **Announce now**, **Cancel retirement** |

![A player due to retire](../../images/02_players/pc_status_retiring.png)

- Note: "Whether the player actually retires on that date is up to the game." — when the retirement day comes, **the game decides whether the player actually retires.**
- Changing the announcement and retirement dates after cancelling retirement, and handling leftover free-agent retirement, still have parts that need checking in weekly advancing.

## 8. QUICK RESET
| Button | What it does |
|---|---|
| **Peak condition — Apply** | Sets condition 1 and 2 to 100, fatigue to 0, and clears injury |
| **Ideal environment — Apply** | Morale 20, clear unhappiness, **clear match-count suspensions** (edits of matches left are undone first) |
| **Restore values from before reset — Undo** | Erases the change records of edits made by this reset (before saving) |

In saves that lack the relevant values, the buttons are disabled.

## 9. Usage examples
| What you want | How |
|---|---|
| **Bring an injured ace back right away** | Injury › **Clear injury** (or Quick reset › Peak condition) |
| **Make recovery short** | Days remaining to 3 |
| **Calm a player full of complaints** | Complaints › **Clear complaints**, morale to 20 → or Ideal environment Apply |
| **Free a player who cannot play because of a ban** | Suspensions › Delete, or Ideal environment |
| **Withdraw a veteran's retirement** | Retiring › **Cancel retirement** |
| **Create transfer rumors for this player** | Interested clubs › **Add club** |
| **Fully recover the whole team** | The **Full recovery** quick button in [player bulk edit](04_bulk_edit.md) |

## 10. Verification level
| Feature | Status |
|---|---|
| Clear/add injury | **Verified in the game** (user's game check) |
| Add complaint (`Transfer wish` etc.) | Game load and display confirmed for a copy with bit 0 added (phone). Other bits and removal not verified |
| Add suspension (Super Cup · league suspension) | Reflection confirmed on a phone (user's check). For suspension removal and serving, up to load safety |
| Booking card count | The game screen does not show the card count, so **cannot be verified** (up to the successful load of 2 added copies) |
| Condition · fatigue · morale, retirement, interested clubs, quick reset | PC verification stage (some implementation confirmed) |
