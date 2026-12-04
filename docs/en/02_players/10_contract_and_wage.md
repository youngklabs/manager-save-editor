# Contract Tab: Club · Contract Period · Wage · Status · Release Clauses · Market Value

> **Where**: **Players** › select a player › **Contract** tab (the third tab)  
> **Supported versions**: FMM26 / FMM27

## 1. What you can do in this tab
Edit the player's **club, transfer/loan list status, contract expiry, weekly wage, squad status, sell-on clause, release clauses, and market value**, and see the current **loan information** and **offers received for this player** on one screen. Cards are always shown even if there is no data, and if a value is missing `None` appears under the title.

![Contract tab](../../images/02_players/pc_contract.png)

It has a 3-column layout: **column 1 contract identity (CLUB · PERIOD, ON LOAN) / column 2 money and terms (WAGES, CONTRACT TERMS, MARKET VALUE) / column 3 OFFERS RECEIVED**.

## 2. Card by card

### 2-1. CLUB · PERIOD
| Item | Editable | Description |
|---|---|---|
| **Club** | Read-only | The club (logo + name). Tap to open the club screen. To change the club use club › Transfer tab or [Offers](../05_offers/02_add_offer.md) → [Transfer · loan · reserved transfer](11_transfer_loan_future.md) |
| **Joined** | Read-only | Join date |
| **Contract role** | Read-only | Contract job (player / player-coach etc.) |
| **Transfer status** | Edit | `None / Transfer listed / Transfer request`. Affects how often AI clubs go after this player and the player's attitude |
| **Loan status** | Edit | `None / Loan listed`. **A player who is on loan shows as "None"** (this box is for designating loan-listed players) |
| **Contract start** | Read-only | Contract start date |
| **Contract expiry** | Edit | Change the contract expiry with a calendar |

> If you set the contract expiry **earlier than the current game date**, the contract may be treated as expired (FA) immediately when the game advances. Example: shortening 2034-06-30 to 2027-06-30 puts the player in a state needing renewal talks after the season.

### 2-2. WAGES
**Weekly**: the weekly wage. The tag beside the card title (`KOREAN WON · WEEKLY WAGE`) is **the currency and wage period currently set**. Enter a number in won in the input box, and an easy-to-read conversion (`₩886.36M / wk`) is shown on the right. Change the currency and period (weekly/monthly/yearly) in [Settings](../08_settings/01_display_and_units.md).

### 2-3. CONTRACT TERMS
| Item | Description |
|---|---|
| **Current squad status** | **Current status**. Choices (codes 1–7): Key player · First team · Rotation · Backup · Hot prospect · Prospect · Not needed. "Undecided" if the value is 0 or there is no contract record |
| **Promised squad status** | **Promised status**. The status the club promised at the contract (also an input to the market value calculation) |
| **Add sell-on clause** | Add a **sell-on clause**. Once added, a club and a ratio appear, with **Change club / Remove clause** buttons. When the player is sold later, that club gets a set % of the fee (e.g. Chelsea 20%). |
| **Minimum release** | **Minimum release fee**. A release clause that stops the club from refusing an offer at or above this amount |
| **Relegation release** | **Relegation release fee**. A release clause that applies when the club is relegated |

> Status (current/promised) is **a value the game can recalculate**. In a comparison of saves 21 days apart, about 20% of current statuses changed even without a new contract. Whether an edited value is kept as is in the game has not been checked in the game.

### 2-4. MARKET VALUE
- **Market value**: **directly edit** the market value cache stored in the save (an easy-to-read conversion like `( ₩314.81B )` + an input box). It is used as the selling club's valuation input in negotiations.
- **Purchase price**: the amount for which it can be bought. `Calculating` before the calculation ends, `—` if it cannot be calculated. It **calculates only the sale-acceptance gate** and may not match the game's actual counter-offer amount.

### 2-5. ON LOAN · OFFERS RECEIVED
[Loans and received offers are covered in detail in the next document](11_transfer_loan_future.md).

## 3. Usage examples
| What you want | How |
|---|---|
| **Extend the contract instead of renewing** | Set Contract expiry to a date +3 years. For many players use `+1/3/5 yr extension` in [bulk edit](04_bulk_edit.md) |
| **Raise the wage** (to resolve unhappiness) | Raise the WAGES Weekly value. If the set currency is won, in won units |
| **Promise the player squad status** | Promised squad status as Key player, and match Current too when the player is unhappy |
| **Make an unsellable player** | Enter a very high amount in Minimum release (e.g. 3× market value) |
| **Put a sell-on clause** | Add sell-on clause → choose the previous club and ratio |
| **Lower market value to make a signing easier** | Lower Market value (changes the selling club's valuation input. The effect needs checking in the game) |

## 4. Good to know
- Wages, release clauses, etc. are **amount input boxes**, so on narrow 1280px-class screens long amounts may look cut off (the value is fine).
- **Contract start** is read-only.
- The meaning of some transfer status bits is not fully confirmed. Value changes are at the PC verification (re-parse) stage.
