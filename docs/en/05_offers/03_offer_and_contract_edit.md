# Offer Detail · Editing Terms and the Player's Personal Contract Negotiation

> **Where**: **Offers** › the **open icon** at the left of a row (or player detail › **Contract** tab › pick an offer in **OFFERS RECEIVED**)  
> **Supported versions**: FMM27 saves only

## 1. What this feature can do
View and edit **all terms** of a single offer on one screen.

- Change **which stage** of the negotiation the offer is at (club negotiation → player negotiation → confirmed …)
- Edit the **fee**, **player in exchange**, **sell-on clause**, **buy-back amount**, and **joining time**
- For a loan, edit the **loan period · wage share ratio · buy-out · recall allowed**
- Edit the **player's personal contract** that follows the clubs' agreement (squad status · weekly wage · contract period · release clauses)
- **Discard** an offer you do not like, and **undo** it before saving
- Check on the right in advance how likely the offer is **to be accepted** ([Negotiation outlook](04_negotiation_outlook.md))

## 2. Layout
![Offer detail — a pending-save transfer offer (club negotiation)](../../images/05_offers/03_detail_pending_en.png)

The screen is made of a **header area + three columns**.

| Area (English UI) | Content |
|---|---|
| **Header area** | Player face · name, a **Transfers / Loan** tag, the `selling club → offering club` logos, and on the right the **offer amount** and the **Discard offer** button. The background is split diagonally: **the left is the selling club's color and the right is the offering club's color** (neutral if a free agent). A newly added offer carries a **Pending save** tag. |
| **Column 1 · OFFER INFO** | Terms of the deal between clubs (type · clubs · stage · fee · clauses · joining) |
| **Column 2 · PLAYER CONTRACT NEGOTIATION** | The personal contract terms the offering club presents to the player |
| **Column 3 · NEGOTIATION OUTLOOK** | The negotiation outlook the editor calculates (read-only) |

Edited values are shown in **yellow**, and the revert icon beside each lets you return one box at a time to its original value. No change is written to the save until you press **Save**.

## 3. Column 1 — OFFER INFO
| Item (English UI) | Editable | Description |
|---|---|---|
| **Type** | Read-only | **Transfers** / **Loan**. Cannot be changed on an offer already made. To change the type, add a new one. |
| **Selling club** (**Parent club** for loans) | Fixed | The player's current (parent) club. A free agent shows **Free agent**, and a player with an expiring contract shows `Contract expiring · club name`. |
| **Offering club** | Conditional | Change the offering club. Possible **only at the club negotiation stage** (for free agents and expiring contracts, also during player negotiation). Refused if an offer in progress for the same player and club already exists. In the club picker my club is at the top. |
| **Stage** | Edit | Progress stage dropdown. See section 4 below |
| **Detail** | Display | A one-line description spelling out the current state. See section 5 |
| **Offered amount** | Edit | Offered fee (transfer offers only). A short notation is shown beside the input box. |
| **Player in exchange** | Edit | The player sent along in the trade. Choose from the offering club's squad with **Add player** and clear with ✕. |
| **Sell-on clause (%)** | Edit | Sell-on clause ratio. −/+ or direct input |
| **Buy-back amount** | Edit | Buy-back amount. Empty means none (None) |
| **Joining time** | Edit | Joining time radio buttons. See section 6 |

A **loan offer** shows these items instead of a fee: **Loan period**, **Loan wage share** (wage share %), **Buy-out**, **Recall allowed**. For a newly added loan offer, **Loan fee** is also shown. A loan's joining time is fixed to "Automatic when the window opens", so there is no input.

For offers of **free agents and expiring-contract players** there is no selling club, so the fee · exchange player · sell-on clause · buy-back inputs are hidden.

## 4. Changing the progress stage (Stage)
**Stage** is one of four.

| Stage (English UI) | Meaning |
|---|---|
| **Club negotiation** | The clubs are negotiating |
| **Player negotiation** | After the clubs agree, contract terms are being discussed with the player |
| **Awaiting confirmation** | The clubs and player have agreed, just before Finalize Deal. Appears **only on offers involving my club** |
| **Confirmed** | The deal is confirmed, waiting to join |

**Stages you cannot choose for the kind of offer are removed from the list.**

| Kind of offer | Stages you can choose |
|---|---|
| Normal transfer | All 4 (awaiting confirmation only when my club is involved) |
| **Loan** | Club negotiation / Confirmed (loans have no player negotiation stage). If my club is involved, Awaiting confirmation is also selectable |
| **Free agent** | Excluding Club negotiation (no selling club) |
| **Expiring contract (pre-contract) player** | Excluding Club negotiation. The joining time of Confirmed is fixed to "when contract expires" |
| Competing bid (another club is also bidding) | Shown grouped as **Club negotiation**, and the detail shows "Competing bid" |

> **Offers involving my club can also change stage.** However, news text already stacked in the game's inbox does not change, so the note "Only the stage changes; existing in-game news text will not change." is shown with it.

## 5. Reading the Detail text
The **Detail** line tells you how the game is currently processing this offer.

| Stage | Text | Meaning |
|---|---|---|
| Club negotiation | Offer submitted · waiting for selling club | The offer was made and the selling club's reply is awaited |
| | Selling club is reviewing the offer | The selling club is reviewing the offer |
| | Selling club counter-offered · negotiating | The selling club counter-offered and is negotiating |
| | Competing bid · other clubs are bidding too | Other clubs are also bidding for the same player |
| Player negotiation | Club accepted · player talks not started | The club accepted and player talks have not started yet |
| | Negotiating contract terms with the player / Awaiting player reply (n days left) | Negotiation with the player is in progress |
| Awaiting confirmation | Clubs and player agreed · awaiting confirmation | Waiting for the user's Finalize Deal response |
| Confirmed | Agreed · waiting for joining to be processed | Agreed, waiting for joining to be processed |
| | Waiting for the transfer window to open · joins when it opens / Waiting for end of season to join | Waiting until the joining time arrives |
| | Agreed · joins 2027.07.01 | A **future joining** with a set date |
| | Player refuses to join (reconsideration) | The player refuses to join and the game is judging a reversal (the stage cannot be changed in this state) |

## 6. Changing the joining time (Joining time)
Choose with radio buttons.

| Choice | Effect |
|---|---|
| **Immediately** | Joining is processed on the next advancing day (waits until the window opens if the transfer window is closed) |
| **At end of season** | Joins on the day the season ends → **future contract** |
| **Next transfer window opening** | Joins on the day the next transfer window opens (transfers only) → **future contract** |
| **When contract expires** | Only on pre-contract offers. A fixed value that cannot be changed |

- When the stage is **Confirmed**, changing the joining time also changes the internal stage value. Changing from immediately to end of season puts it in the "waiting for end of season to join" state.
- In the club negotiation and player negotiation stages you only set in advance "the joining time that will apply when it is confirmed later".
- For a **confirmed offer whose joining day is already set as a date** (e.g. a loaned player's permanent transfer next season, `joins 2027.07.01`), the scheduled date is shown fixed as text instead of radio buttons, and changing the joining method in this state has not been opened up.

## 7. Column 2 — PLAYER CONTRACT NEGOTIATION
The personal contract the offering club presents **to the player**.

| Item (English UI) | Description |
|---|---|
| **Squad status** | Squad status (Key player / First team / Rotation / Backup / Hot prospect / Prospect / Not needed) |
| **Weekly** | Weekly wage. A conversion for the wage period is shown beside it. For a loan, **Wage (offering club share)** |
| **Contract start / Contract expires** | Contract start and expiry dates (calendar pick). The expiry cannot be earlier than the start |
| **Minimum release clause** | Minimum release clause amount. None if absent |
| **Relegation release clause** | Release clause amount on relegation. None if absent |

**When this column is grayed out and locked**

| Situation | On-screen note |
|---|---|
| Still in **club negotiation** | "Cannot be edited during club negotiations." — player negotiation comes after the clubs agree, so it cannot be entered. |
| The offer **has no embedded contract yet** | "This offer has no contract yet, so it cannot be edited (the game creates it on agreement)." — the game creates the contract at the moment of agreement, so it cannot be edited beforehand. |
| Loan | The loan period and wage ratio follow column 1. Here you edit only status and wage share. |

> **The most common way to change contract terms**: raise a club-negotiation offer to **Player negotiation** or **Confirmed**, then set the weekly wage and contract period in column 2.

## 8. Discarding an offer (Discard offer)
Offers are **ended, not deleted**. Press **Discard offer** at the right of the header area and a list of **reasons that fit the current stage** appears; choose a reason and confirm, and the offer becomes "To be discarded". **It disappears from the list when you save.** If you change your mind, return it with **Undo discard** before saving.

| Stage | Reasons you can choose |
|---|---|
| **Club negotiation** | Selling club rejects · Offering club withdraws · Just discard |
| **Player negotiation** | Player rejects contract · Selling club reverses · Offering club withdraws · Just discard |
| **Awaiting confirmation** | Selling club rejects · Player rejects contract · Offering club withdraws · Just discard |
| **Confirmed** | Rejected by bidding club · Selling club reverses · Player reverses confirmation · Player refuses to join (refusal · reversal judgment) · Just discard |

- For a **loan**, player-related reasons are removed; for a **free agent**, selling-club reasons are removed; for an **expiring contract (pre-contract)**, selling club reversal is removed.
- How the game handles it on the next advancing day differs by reason (based on the game code analysis; not every case was checked directly in the game). Example: **Player refuses to join** makes the game run a "reversal judgment" and the deal may continue, whereas **Player reverses confirmation** ends straight away with the player's refusal confirmed. If you want to end it for sure, choose a reason like **Just discard** or **Selling club rejects**.

## 9. Detail of a pending-save offer
A newly added offer (before saving) is the same screen, but the header shows **Pending save** and there are two buttons below.

- **Edit entered values** — reopens the add popup to fix the terms.
- **Cancel adding** — removes this offer.

![Edit entered values · Cancel adding buttons on a pending offer detail (Korean UI)](../../images/05_offers/03_pending_detail_buttons_ko.png)

For a pending-save offer the negotiation outlook reflects the current offering club, amount, and ratios as they are.

## 10. Editing examples
| What you want | How |
|---|---|
| The selling club seems likely to refuse, so raise the amount | Raise **Offered amount** in column 1, and adjust while watching **Min. acceptable fee** and the **Current offer too low / passes** text in column 3 |
| Do not join now; have the player come when the season ends | Keep **Stage = Confirmed** and set **Joining time = At end of season** |
| Stop the parent club from recalling a loan midway | **Recall allowed = No** on the loan offer |
| Fix a permanent signing amount during a loan | Enter an amount in **Buy-out** |
| Have the original club profit when the signed player is sold later | Enter **Sell-on clause (%)** |
| Get rid of this offer | **Discard offer** → choose a reason → Save |

## 11. Good to know
- The editor edits **the values of the offer record**. As the game advances the date it processes acceptance, rejection, and joining based on those values, so changing a value does not guarantee the result immediately.
- **Offers involving my club are linked to the progress flow of the game's inbox.** Even if the editor changes the stage, news text already stacked stays as it is.
- Every value on this screen is based on **the structure confirmed in FMM27 saves**. Some stages and combinations were verified only up to writing and re-parsing on PC, and there are cases that could not be played through to the end in the game. Be sure to back up important saves.
