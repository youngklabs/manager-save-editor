# Club Finances Tab: Transfer Budget · Wages · Financial Rules

> **Where**: **Club** › select a club › **Finances** tab  
> **Supported versions**: FMM26 / FMM27 (regular clubs only. **National teams do not have this tab**)

## 1. Screen
![Finances tab](../../images/04_clubs/pc_club_finance.png)

There are three cards. Amounts are shown in the currency and wage period from Settings (the card-title tag `KOREAN WON · WEEKLY WAGE`); in input boxes you enter a number in that currency, and an easy-to-read conversion appears to the right (or below).

## 2. TRANSFERS
| Item | Editable | Description |
|---|---|---|
| **Transfer budget** | Edit | Transfer budget. In the picture: ₩451,091,640,106 (about ₩451 billion) |
| **Transfer spending** | Read-only | Transfer spending (shown only for your own club) |
| **Transfer income** | Read-only | Transfer income (shown only for your own club) |
| **Budget used** | Read-only | Budget already used |

- The note `Leave blank to keep the saved value.` — if you **leave a box empty, the saved value is kept.**
- The function to set a transfer fee in the Transfers tab has been removed; the budget is changed only in this box.

## 3. WAGES — read-only
| Item | Description |
|---|---|
| **Current wage total** | Current wage total (picture: ₩7.75B / wk) |
| **Top current wage** | Current top wage (picture: ₩886.36M / wk) |

> **The wage budget (cap) is not edited.** The wage budget the game shows on screen is not a single value read straight from the save but a value the game calculates, and when an arbitrary field was opened as an edit box, it did not match the screen. Your own club's wage limit has a separate mechanism (a value in the manager block), but it has not been opened yet.

## 4. FINANCIAL RULES
| Item | Editable | Description |
|---|---|---|
| **Spending limit** | Edit | Regulation limit (picture: 65,656,500,000) |
| **Current rule spending** | Read-only | Current regulated spending (picture: −₩661.4B). **Its meaning is not fully confirmed** |
| **Remaining limit** | Read-only | Remaining limit |
| **Rule status** | Read-only | Regulation status (picture: `Fully compliant`) |
| **Revenue share** | Select | Revenue reflection rate `50%` / `100%` |

## 5. Usage examples
| What you want | How |
|---|---|
| **Secure transfer funds** | Enter the amount you want in Transfer budget (e.g. ₩1 trillion) |
| Free a club whose transfers are blocked by regulation | Raise Spending limit to gain Remaining limit |
| Many clubs' budgets at once | [Club bulk edit](01_search_filter_bulk.md) transfer budget · regulation limit (set · change · %) |
| Check what I have spent | Transfer spending / Transfer income (your own club) |

## 6. Good to know
- Even if you raise the budget a lot, **other values (club balance, regulated spending) are not adjusted automatically.** If regulated spending exceeds the limit the game may restrict transfers, so check both values together.
- This season's profit and loss and the regulation record of the last 4 seasons are neither shown nor edited because their meaning is not yet confirmed.

## 7. Verification level
Editing Transfer budget and Spending limit is verified on PC (re-parse). The effect of these values on in-game transfer behavior has not been checked on a device for every case.
