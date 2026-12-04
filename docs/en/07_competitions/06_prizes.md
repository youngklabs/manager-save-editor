# Competition Prize Money Tab: Position Prizes · TV Revenue · Bonuses · Relegation Support

> **Where**: **Competition** › select a competition › **Prize money** tab  
> **Supported**: FMM27 (amounts are shown and entered in the currency chosen in Settings)

## 1. The screen
![Prize money tab](../../images/07_competitions/pc_comp_pl_prize.png)

| Card (as in the picture) | Items | Editing |
|---|---|---|
| **TV REVENUE** | **Base season TV revenue** — base TV income distributed to participating clubs at season start (in the picture ₩150.86B) | Edit |
| **POSITION PRIZE MONEY** | **Position 1 ~ 20** — prize by final position (in the picture 1st ₩99.61B … 20th ₩4.88B) | Edit |
| **PARACHUTE PAYMENT** | **Parachute payment** amount (₩76.91B) · **Payment year** (`3 years`, support for relegated clubs) | Edit amount |
| Round / appearance / win bonuses | Round-progress · appearance · win bonuses | Edit (only competitions that have them; competitions whose amount is fixed in code have no field) |
| Attendance ranking · past results prizes | Amounts per table | Edit (only that competition) |

The first three cards in the table were confirmed on the Premier League screen; a card with no value shows a single note such as "no position prizes registered".

## 2. How to use
- Type an amount straight into a number field and a readable conversion such as `₩37.52M` appears beside it.
- Save with the top **Save**. These values affect the whole competition, so change big amounts one step at a time.

## 3. Examples
| Goal | How |
|---|---|
| **A bigger title prize** | Raise Position 1 in POSITION PRIZE MONEY |
| **Help lower clubs' finances** | Raise the lower Positions and Base season TV revenue |
| Rescue relegated clubs | Raise Parachute payment |

## 4. Verification level and limits (important)
- Verified on PC. **Whether the actual in-game payout changes has not been checked.**
- A season in progress uses a **compressed copy** inside the save, so editing only the table **may not apply to the current season.** The converted TV amount is matched at the same ratio as an estimate.
- Some leagues pay prizes through **dedicated calculation code**, so editing here may not apply to them.
- The match-TV item (`MtTv`) is **excluded** because no code that reads it was found.
- Not every prize item of every competition has been fully interpreted (interpretation is ongoing).
