# Negotiation Outlook · Minimum Acceptable Fee · Maximum Offerable Fee · How to Read Player Interest

> **Where**: **Offers** › open an offer › right column 3 **NEGOTIATION OUTLOOK**  
> **Supported versions**: FMM27 saves only (read-only calculated values)

## 1. What this feature can do
Things you normally learn in the game only **after being rejected** by actually submitting an offer, the editor shows **in advance** in the right column of the offer detail.

- **From what amount** the selling club will accept (minimum acceptable fee)
- **Up to what amount** the buying club can pay (maximum offerable fee)
- Whether the player **will agree to the move** (player interest)
- The buying club's **transfer budget · squad · transfer restrictions · contract expiry · release clauses · market value**
- **Competing offering clubs** after the same player

Adjusting the offer amount while watching these values lets you tell "an offer that will be rejected for being too low" from "an offer more expensive than necessary". Conversely, when selling your own player you can estimate the ceiling the other side can pay.

> **An honest note on accuracy**: these values are **reference predictions** calculated by porting the game's negotiation calculation into the editor after analysis. Comparison with the analysis code is done, but **a 1:1 comparison against the game screen has not yet been finished for all cases.** If a value cannot be obtained it is shown as "Cannot calculate / Not computable", and numbers are never made up.

## 2. Layout
![Negotiation outlook column on the right of an offer detail](../../images/05_offers/01_offer_detail.png)

| Row (English UI) | Meaning |
|---|---|
| **[Selling club] Min. acceptable fee** | The lower bound at or above which the selling club is expected to accept |
| **[Offering club] Max. offerable fee** | The upper bound the offering club can hold out to in negotiation |
| **Player interest** | How likely the player is to accept this move |
| **Transfer budget left** | The offering club's remaining transfer budget |
| **Squad** | Number of players in the offering club's squad |
| **Transfer restriction** | Whether there is a transfer restriction by rules such as league and nationality |
| **Current contract expires** | Days left until the player's current contract expires |
| **Release clauses** | The release clause amounts in the player's contract |
| **Market value** | The player's market value |
| **Competing bidders (N)** | Opens the list of other offers in progress for the same player |

## 3. Item-by-item explanation

### 3-1. Selling club minimum acceptable fee (Min. acceptable fee)
The amount is shown beside the selling club's **logo and name**, and below it a verdict line says **whether the current offer passes**.

| Shown | Meaning |
|---|---|
| **about £287.5M** (bold) | The amount at or above which it is expected to be **accepted regardless of competition** |
| **from £xx if competition is weak** | The lower bound showing the offer may pass **even from this amount** if competing bids are weak (omitted if equal to the amount above) |
| **Current offer passes** | The amount currently offered is at or above the passing line |
| **Current offer too low** | The amount currently offered is lower even than the lowest line, so rejection is likely |
| **Depends on competing reaction** | Between the two lines. Depends on how competing clubs react |

Example: in a situation like the picture above, if Tottenham offers Haaland 120 million and the minimum acceptable fee comes out to about 287.5 million, **Current offer too low** is shown. Raise the amount and find the point where the text changes to **passes**.

- The verdict text appears only during **club negotiation / player negotiation**. It is not shown for offers already confirmed.
- Offers for **loans · free agents · expiring-contract players** have no fee negotiation between clubs, so they show **"Not applicable (no club negotiation)"**.
- When the bidding clubs are AI clubs, the calculation reflects the evaluation reference values the game has set.

### 3-2. Offering club maximum offerable fee (Max. offerable fee)
This is **the highest amount the offering club can accept without giving up in negotiation**. When you are the seller it serves as ceiling information: "the other side will accept up to this amount".

- If no value is shown and it says **"We are buying · n/a"**, it means **you are the buyer**, so the other side's ceiling is not needed.
- If the value cannot be obtained, **Cannot calculate**.

### 3-3. Player interest
Shows whether the player will agree to the transfer offer with a colored dot and **one word**.

| Shown | Color | Meaning |
|---|---|---|
| ● **Likely to accept** | Green | The player is likely to agree to the move |
| ● **Difficult** | Orange | Hard to persuade |
| ● **Will refuse** | Red | Expected to refuse |
| ● **Cannot calculate** | Gray | The needed information could not be read from the save |

This verdict is calculated from the offering club's appeal, the player's current state and contract, the size gap between clubs, and so on. **The result differs if you change the offering club, even for the same player.** It is good to check before moving to the player negotiation stage.

### 3-4. Supporting information
| Row | How to read |
|---|---|
| **Transfer budget left** | The offering club's remaining transfer budget. If the offer amount is larger than this, doubt whether the club can actually pay. If it cannot be read: "No finance record". |
| **Squad** | The number of players in the offering club's squad (e.g. 40 players). A club with a full squad finds it hard to take more players. |
| **Transfer restriction** | **No restriction** or **Restricted (…)** — for example it explains combination rules such as a Russian club and a Ukrainian national team player. If club nation information cannot be obtained: "Restricted (no club nation info, game rule)". |
| **Current contract expires** | Example: `in 2859 days`. A player whose contract is about to end can be accepted by the selling club for a lower amount. If already expired: `n days ago`. |
| **Release clauses** | If the player's contract has a release clause, the amount is shown. If the offer is at or above the release clause, the selling club cannot refuse. None if absent. |
| **Market value** | The market value the editor calculates from current ability, age, contract, and so on |

### 3-5. Competing bidders
Press the **Competing bidders (N)** button to see a table of **other offers in progress** for the same player. It shows the offering club · type · amount · stage, and **Open this offer** on each row jumps straight to that offer's detail. If none: "No other offers in progress for this player."

## 4. Ways to use it
| Situation | How to use it |
|---|---|
| You want to know the **right amount** before submitting a signing offer | Add the offer as pending save first, open the detail, and adjust the amount until **Min. acceptable fee** reads **passes** |
| You want to cut **offers that overpay** | Find offers far larger than the minimum acceptable fee and lower the amount |
| You want to **sell your own player at the highest price** | Compare **Max. offerable fee** across the offers on your player and choose the club with the highest ceiling |
| The player seems likely to **refuse** | If **Player interest** is **Will refuse**, change the offering club to a bigger club and check again |
| You want to know whether there is **competition** | Open **Competing bidders** and check the other offering clubs and amounts |

## 5. Good to know
- It is **read-only**. You cannot edit values in this column directly; if you edit column 1 (offer terms) or column 2 (player contract), **the result is recalculated immediately**.
- Some inputs, such as the selling club's reputation, club finances, and market valuation, are **obtained as approximations** from the save, so they **may differ** from game screen values. Treat them as "roughly this level".
- A **pre-arranged transfer** in the starting save (a confirmed offer the game already agreed) was agreed regardless of this calculation, so it does not show a "passes" mark.
- For squad limits (e.g. 40/40) there is no confirmed rule, so only the head count is shown.
