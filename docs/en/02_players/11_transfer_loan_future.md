# Transfers · Loans · Future Contracts · Received Offers (Right Side of the Contract Tab and the Loan Card)

> **Where**: player detail › **Contract** tab › **ON LOAN**, **OFFERS RECEIVED**  
> **Supported versions**: FMM26 / FMM27 (the received offers link is for saves with the FMM27 offers table)

## 1. Know this first — this tab has no "send away" button
In the player Contract tab you only **view the current state and change the transfer list status**. Actually sending a player to another team is done in the three places below.

| What you want | Where | Document |
|---|---|---|
| **Right now**: transfer to another club / loan out / release to free agency / sign | **Club detail › Transfer tab** | [Club Transfer tab](../04_clubs/06_squad_and_staff.md) |
| Transfer at a **future time** (end of season · contract expiry · next transfer window) / **advance negotiation stages** / stage club and player agreement | **Offers › Add offer** | [Add offer](../05_offers/02_add_offer.md) |
| Edit the terms of an offer already in place | Offers list | [Offer and contract editing](../05_offers/03_offer_and_contract_edit.md) |

> `OFFERS RECEIVED` and `ON LOAN` seen in the player-side tab are **windows for checking those results**.

## 2. OFFERS RECEIVED
A read-only card showing **offers in progress + future contracts** on this player as one list.

![A player with received offers](../../images/02_players/pc_contract_offer.png)

| Element | Description |
|---|---|
| **Green `↗` icon** | Tap to go to **that offer's detail in the Offers menu** |
| Kind | Transfer / Loan |
| Club | The offering club's logo + short name. Tap to open the club screen |
| Amount | The fee. `—` if 0 |
| Stage | Club talks · Player talks · Awaiting · Agreed |

- **`Agreed (future)`** — an offer that is confirmed but **whose joining is in the future**. The joining method is "at end of season / when contract expires / next transfer window opening", or the method is "Immediately" but the joining day is later than the game date (a permanent move after a loan, etc.). The picture above shows another club's confirmed (future) offer on a player whose contract ends 2026-12-31 (the table is narrow so `Agreed (future)` looks cut off).
- If it is being discarded by an edit it shows `To be discarded`.
- If there are 0, `None` under `OFFERS RECEIVED (0)`.
- For saves where the offers table could not be read (FMM26, etc.), the older summary (received offers + future contract) is shown in the same row shape, without the `↗` icon and with the stage as `In progress`.

> **What is a future contract?** A **transfer already agreed with another club** even though the player still has a contract with the current club (a free transfer joining after the contract expires, etc.). The editor treats it as one offer that is "confirmed + joining in the future", and in [Add offer](../05_offers/02_add_offer.md) you can create it with the joining time "when contract expires", with examples in [Offer recipes](../05_offers/06_offer_recipes.md).

## 3. ON LOAN
Has values only **when the player is out on loan** (`None` otherwise).

![A player on loan](../../images/02_players/pc_contract_loan_lower.png)

| Item | Description |
|---|---|
| **Parent club** | The original club |
| **Borrowing club** | The club borrowing the player |
| **Loan start / Loan end** | Loan start and end dates |
| **Wage share (borrowing club)** | The borrowing club's wage share ratio (e.g. 100%) |
| **Can be recalled** | Whether the parent club can recall midway |
| **Buy-out** | The loan buy-out (permanent transfer clause). `None` if absent |
| **Open parent club** | Go to the parent club's screen |
| **Return from loan** | **Loan return** — puts the player back at the parent club. When pressed, a `Pending save` mark appears, and **Undo loan** appears in the same place. |

- For a player on loan, **CLUB · PERIOD › Club** should be read together with the parent/loan information, not as the **borrowing club** (in the picture above: Parent club York City FC, Borrowing club Grimsby Town FC).
- Editing detailed loan terms (period · share ratio) is not finished. To create a new loan or change terms, use the club Transfer tab or Offers.

**Examples**
| What you want | How |
|---|---|
| **Bring a loaned-out prospect back now** | That player's Contract › ON LOAN › **Return from loan** → Save |
| **Cancel the return** | **Undo loan** (only before saving) |

## 4. Transfer and loan status (CLUB · PERIOD)
- **Transfer status**: `None / Transfer listed / Transfer requested`
- **Loan status**: `None / Loan listed`
- These values are **markers** that "there is willingness to sell (loan out) this player". They affect the chance of other clubs making offers and the player's attitude, but **they do not create offers automatically.** To create offers yourself, use Offers › Add offer.

## 5. Summary: what to use when
| Situation | How |
|---|---|
| Sell my player **right now** | Club Transfer › player transfer → transfer to another club |
| **Send out** on loan | Club Transfer › loan out (loan start and end dates) |
| **Send a player whose contract is ending to another team in advance** | Offers › Add offer → joining time "when contract expires" |
| Stage a **fee negotiation** with another club | Offers › add at the club negotiation stage ([Offer recipes](../05_offers/06_offer_recipes.md)) |
| Release (FA) | Club Transfer › release to free agency |
