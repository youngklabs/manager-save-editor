# Competition Rules Tab ②: Foreign & Squad · Loan Limits · Permit, Contract & FFP

> **Where**: **Competition** › select a competition › **Rules** tab › **Foreign & squad** / **Permit, contract & FFP** sub-tabs  
> **Supported**: FMM27 · the first three sub-tabs are in [Rules ①](04_rules_match_discipline_transfer.md)

Both sub-tabs have the `National rules shared across all Men competitions in <nation>.` band at the top. They are **national rules shared by all men's competitions of that nation**, so editing in one place applies to all of the nation's competitions.

## 1. Foreign & squad
![Foreign & squad](../../images/07_competitions/pc_comp_rules_squad.png)

### 1-1. SQUAD, FOREIGN & HOMEGROWN LIMITS
The title row `Tier 1 league rules · Active for this competition` means the rule bundle currently applied to this competition.

| Item | Editing | Description |
|---|---|---|
| **Nation-trained HG in squad (At least)** | `[− 8 +]` | **Minimum** number of nation-trained (homegrown) players |
| **Max squad size (At most)** | `[− 25 +]` | **Maximum** registered first-team players |

Depending on the rule bundle, some competitions show more rows, such as foreign-player (including non-EU) limits and U-22 counts.

### 1-2. LOAN LIMITS
Two kinds of rows are mixed.

| Display | Meaning |
|---|---|
| Grey text + **Apply** | **Rule-present (condition) items.** A flag that the rule exists/applies with no number input; **the exact behavior of the Apply button was not confirmed in this page.** The title holds the condition, for example `Loan expiry date (Domestic · Tier 1 ~ Tier 4)`, `Emergency GK loan if no senior GK` (an emergency GK loan is allowed when there is no senior GK), `Long-term loans must expire inside window`, `Loanee can play for parent reserve team` |
| Bold text + `[− n +]` | **Numeric limits.** For example `Long-term loans at once (Domestic players)` 2 · `Long-term loans per season (Domestic players)` 4 · `Long-term loans from one club per season` 1 · `Foreign U23 loans from higher division` 2 |
| `No restriction` + **Set** | No limit. Press Set to impose one (for example `Total loan signings per season (Foreign players)`, `Loan players held at once (Foreign players)`) |
| `0 (Forbidden)` + **Changed** | The current value 0 = forbidden. Press to change it (`Foreign U23 loans from same/lower division`) |

**Examples**
| Goal | How |
|---|---|
| **Lift the first-team size limit** | Set Max squad size to `40` etc. |
| **Relax the homegrown requirement** | Nation-trained HG `8 → 4` |
| Limit foreign loans to **N per season** | `Total loan signings per season (Foreign players)` Set → enter a value |

## 2. Permit, contract & FFP
![Permit, contract & FFP](../../images/07_competitions/pc_comp_rules_fin.png)

### 2-1. WORK PERMIT RULES
Each case has an assessment method and a processing period.

| Bundle | Items |
|---|---|
| **Foreign transfer (no permit)** — signing a foreign player without a permit | **Assessment type** (in the picture: `UK Brexit points system`) · **Review period** (for example `Within 1 week`) · **Application / appeal fee** (currency follows Settings) |
| **Foreign transfer (with permit)** — holders of a permit | Assessment type · Review period (`Immediate`) |
| **Contract renewal** | Assessment type · Review period |
| **Staff hiring** | Assessment type (`UK non-player (staff)`) |
| **Appeal (incl. ESC)** — appeals (including exceptional-circumstances review) | Assessment type (`England appeal system`) · Review period · fee |

### 2-2. CONTRACT, WAGE & SIGNING RULES
| Item | Description |
|---|---|
| **Pre-contract period (days)** `[− 183 +]` | How many days before expiry a player may agree a **pre-contract with another club** (in the picture 183 days ≈ 6 months) |

Depending on the competition, minimum wage, wage cap and maximum contract length rows may also appear in this card.

### 2-3. FINANCIAL FAIR PLAY (FFP)
There are several **Financial rules (Tier n)** bundles, each with the items below. A row is omitted when the bundle has no such value.

| Item | Description |
|---|---|
| **Assessment period (years)** | Financial assessment period in years |
| **Allowed deficit limit** | Allowed deficit (amount) |
| **Owner investment limit** | Owner investment limit (amount) |
| **Breach sanction** | Kind and size of the sanction. For example `Points deduction` 5 points · `Fine` amount · `Transfer embargo` 2 months (shown read-only) |

**Examples**
| Goal | How |
|---|---|
| **Remove the FFP points deduction** | Breach sanction: Points deduction `5 → 0` |
| Widen the deficit limit | Enter a large amount in Allowed deficit limit |
| Pre-contract period 6 months → 1 year | Pre-contract period `365` |
| **Make permit review immediate** | Review period `Immediate` |

## 3. Verification level
- Item names, bundle structure and reading values were **checked on PC**, and some Premier League values matched the game's rules screen.
- Some fields (for example foreign-player limit details and some contract items) have **meanings not fully confirmed** in FMM27.
- The same rule can show different rows depending on the competition or nation screen. If something looks odd, compare with the original instead of editing.
