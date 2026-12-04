# Add Injury · Complaint · Suspension · Booking Popups

> **Where**: **Players** › select a player › **Status** tab › the add button of each card  
> **Supported versions**: FMM27
> The cards as a whole are described in the [Status tab](12_status_and_recovery.md). This document explains the **four add popups** (injury · complaint · suspension · booking) one by one in detail.

## 0. Know this first
| Popup | Where it opens | What it does |
|---|---|---|
| **Add injury** | INJURY card › **Add injury** | Creates a new injury for the player |
| **Add complaint** | COMPLAINTS card › **Add complaint** | Choose several complaint kinds and turn them on |
| **Add suspension** | SUSPENSIONS · BOOKINGS card › **Add suspension** | Choose a competition and create a number of matches of suspension |
| **Add booking** | Same card › **Add booking** | Choose a competition and start accumulated bookings (card count) |

- Pressing **Add** in the popup **does not save to the file right away.** An "about to be added" row appears on the player screen, and it is written to the save only when you press the top **Save**. The about-to-add row has **Undo**, so you can cancel before saving.
- Input outside the popup's value range is refused.

## 1. Add injury
![Add injury popup](../../images/02_players/pc_dlg_injury_add.png)

| Item | Description |
|---|---|
| **Body part** | The body part list. The picture above is `Foot / Ankle` |
| **Kind** | The injury kind belonging to the chosen body part. The picture above is `twisted ankle`. There are about 83 kinds, and the names are estimated translations |
| **Start date** | Injury start date. The default is the game's current date (picture: 2026-08-22). Change it with the calendar icon |
| **Total days out** | Total days out. Adjust with `[− 15 +]` |
| Note line | Shows the default days out for this kind and a **deviation of up to +25 days** (picture: default 15 days) |

- Note under the popup: **"Adding lowers both condition values to 90% or less, and the injury progresses from the game date."**
- For a player already injured, the injury card turns into detail rows, so the flow is to first clear it with **Clear injury** and then add again.

**Examples**
| What you want | Input |
|---|---|
| Make the ace **rest for 2 weeks** (staging) | Body part `Foot / Ankle` › Kind `twisted ankle` › Total days out `14` |
| Create a **long-term injury** (out for the season) | The same way with Total days out `200` or more |
| **Adjust only the remaining time** of an existing injury | Not the add popup but **Days remaining** in the [Status tab](12_status_and_recovery.md) |

**Verification level**: adding and clearing injuries was confirmed by the user in the game.

## 2. Add complaint
![Add complaint popup](../../images/02_players/pc_dlg_unhappy_add.png)

You can choose **several at once** from a checkbox list, and the list scrolls. There is no explanatory text, only names. The top items in the picture are:

`Wants a transfer` · `Wants new contract` · `Wants playing time` · `Mindful of media/fans` · `Overwork/injury worry` · `Training complaint` · `Feels pushed out` · `Wants higher league` · `Lacks manager support` · `Manager attitude/treatment` · `Training criticism` …

- The kinds you can add are **35**. The 8 kinds the game manages automatically for stages and triggers are not in the list and can only be cleared (the **Cleared** button in the Status tab COMPLAINTS).
- For a **player with no contract**, the **Add complaint** button is disabled.
- Adding turns on the complaint bit in the player's contract and **lowers the mood value to −50 or below.** The game may clear this value again in its daily processing.

**Examples**
| What you want | Choose |
|---|---|
| Create a situation where the player **demands a transfer** | `Wants a transfer` |
| Stage a contract renewal negotiation | `Wants new contract` |
| Stage unhappiness over competition for a place | `Wants playing time` + `Feels pushed out` |

**Verification level**: a save with `Wants a transfer` (bit 0) added opened in the phone game, and the notice "considering leaving the team" was confirmed to appear. Other items are at the PC verification stage. The mood value (−50) was not directly reflected in the game's morale display.

## 3. Add suspension
![Add suspension popup](../../images/02_players/pc_dlg_ban_add.png)

| Item | Description |
|---|---|
| **Competition** | A **Choose competition** dropdown. At the top, based on the player's club, **★ all domestic competitions › ★ league › ★ cup** are pinned, and below in order continent › country › individual competitions |
| **Suspension games** | Number of suspension matches `[− 1 +]`, **1–20** |
| Note line | "Served matches start at 0 and the date is the game's current date." |

- **If a suspension already exists for the same scope, a warning is shown** and **Add** turns off.
- A player can have **up to 6** suspension items.
- Choosing a whole country or continent makes a suspension that applies to every competition in that scope.

**Examples**
| What you want | Choose |
|---|---|
| A league **3-match suspension** | Competition `★ league`, games `3` |
| Suspended only in cup competitions | `★ cup`, games `1` |
| Suspend in **all domestic competitions** of that country | `★ all domestic competitions`, games `5` |

**Verification level**: adding Super Cup and league suspensions was confirmed by the user to be reflected on a phone. Continent and country level expansion is verified only on PC. Suspension removal was confirmed only up to load safety.

## 4. Add booking
![Add booking popup](../../images/02_players/pc_dlg_booking_add.png)

| Item | Description |
|---|---|
| **Competition** | Choose the competition where bookings accumulate. The same list structure as add suspension |
| **Starting cards** | Starting card count `[− 1 +]`, **1–9** |

- A booking attaches to the **competition's booking rule number**. If you choose a competition with no rule (such as a country with no competition in progress), the notice "This competition has no booking rule, so it cannot be added" appears and **Add** turns off.
- If bookings already exist or are about to be added for the same rule, a warning is shown and **Add** turns off.
- Choosing `○○ all domestic competitions` adds one to every booking rule of that country (league · cup · super cup, etc.). A continental competition is added to country-less competitions such as the Champions League.
- Up to **8** booking items accumulate on one player.

**Examples**
| What you want | Choose |
|---|---|
| Create a state where one more booking means suspension | Choose the league, with Starting cards one fewer than the league's suspension threshold |
| Start accumulating Champions League bookings | Choose the continental competition, cards `2` |

**Verification level**: the game screen does not show booking card counts, so **game verification is not possible**. It was confirmed up to the successful load of 2 added copies.

## 5. The flow after the popup
1. **Add** in the popup → an "about to be added" row on the card.
2. If needed, cancel with **Undo** on the row.
3. Record to the save with the top **Save** → load in the game and check.

> The bulk work of putting the same suspension or booking on many players has a different support range, so first check the item list in [player bulk edit](04_bulk_edit.md).
