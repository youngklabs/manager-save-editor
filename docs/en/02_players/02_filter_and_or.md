# Player Filters: Building Conditions · AND/OR Boxes · Full Item Guide

> **Where**: **Players** › left panel **FILTERS**  
> **Supported versions**: FMM26 / FMM27 (some items are active only in FMM27 saves)

## 1. What this feature can do
Out of tens of thousands of players, build a condition like **"CA 150 or more, age 23 or under, and a contract with 1 year or less left"** and narrow the list instantly. Conditions are grouped in two levels.

- **Conditions inside one box are AND** (all must be satisfied)
- **Between boxes is OR** (satisfying any one box is enough to include)

Filters are **read-only**. They do not change the save, and the result list becomes the target of [bulk edit](04_bulk_edit.md).

## 2. Screen and basic operation

### 2-1. Initial state
Just one empty box and the **Add filter** button. **Clear all** returns to this initial state at any time.

![Filter initial state](../../images/02_players/pc_filter_01_players_empty.png)

### 2-2. Creating a condition row
1. Press **Add filter** in a box to open the **add filter window**.
2. Type an item name in the search box at the top, or find it with the top-level category tabs (**All · Attributes · Personal · Contract · Career · Positions & Preferred Moves · Status · Rating · Relations**) and the sub-categories.
3. Tap an item and **one condition row** appears in the box.

![Add filter window](../../images/02_players/pc_filter_02_picker_category.png)

> Some items in the list show only a **group name**. Example: choosing `Technical and mental` creates a row, and **inside that row** you choose a specific attribute such as Heading or Crossing. Personality values, position proficiency, language proficiency, and international records work this way.

### 2-3. Parts of a condition row
`[item] [comparison ▼] [value] ✕` — three boxes.

| Box | Description |
|---|---|
| Item | A fixed label, or a detailed item choice (e.g. which attribute) |
| Comparison | `At least` · `At most` etc. for numbers, `contains · does not contain` for lists, `contains · does not contain · exactly` for roles |
| Value | Number or date input, or a **search picker** for things like clubs, countries, and languages |
| ✕ | Delete just that row |

If you leave the value empty, an orange **Input required** tag appears and **that row is not reflected in the search** (the result will not suddenly vanish entirely).

![CA condition row](../../images/02_players/pc_filter_04_row_ca.png)

### 2-4. AND boxes and OR boxes
- **Add filter**: add a condition to the same box → **AND**
- **Add condition**: add a new box → **OR** is shown between boxes
- **Remove condition**: delete that whole box

![Second box](../../images/02_players/pc_filter_05_second_box.png)

## 3. Examples
| What you want | How to build it |
|---|---|
| **Young prospects to sign cheaply** | 1 box: `PA at least 150` AND `Age at most 21` AND `Contract months remaining at most 12` |
| **Right-footed forwards or wingers** | Box A: `Natural contains ST` + `Preferred foot Right` / Box B: `Natural contains AML, AMR` + `Preferred foot Right` (OR between boxes) |
| **Growth players with a large PA vs CA gap** | `PA − CA at least 40` |
| **Check injured players** | Status › Currently injured = Yes |
| **Players my team can sign** | Contract › `Our team transfer outlook at least Difficult` (includes Likely to accept · Difficult) — calculated value, see the [header area guide](05_header_and_summary.md) |
| **Players with offers received** | Contract › Offers › `Active offers = Yes` |
| **Player-managers** | Personal › Role: a `contains Player` row and a `contains Manager` row in the same box with AND |
| **Regen players** | Personal › Regen item (active once the app has opened the save and the regen index is ready) |

## 4. Comparison methods explained
- **Role**: values are player · manager · coach · scout · medical staff. `contains` (at least one), `does not contain` (none), **`exactly` (has only the chosen roles)**. Example: `exactly Player` means "player-only people". In the FMM27 sample save there are 0 people who have only "coach" (a coach always has a manager record too).
- **Job (Contract › Job)**: `No contract · Player · Player-Coach · Player-Manager · Player-Assistant manager`. Decided by the club job slot.
- **Our team transfer outlook**: comparison `equal · not · at least · at most`, and the value is not a number but one of **Likely to accept · Difficult · Will refuse · Cannot calculate**. `at least/at most` are computed with the larger being better (Likely to accept > Difficult > Will refuse > Cannot calculate). If the manager has no club, everyone is `Cannot calculate`. It is an approximate calculation, so its accuracy is the same as noted in the [header area](05_header_and_summary.md).
- **Rating**: `Current rating`/`Growth rating` work by choosing a position and role first. The editor calculates them with its own model, so they may appear dimmed (disabled) until the calculation finishes right after opening a save.
- Items whose values **cannot be read** from the save are not treated as "none"; they are handled as unknown or disabled (in preparation).

## 5. Full table of player filter items (94 groups)
Every group you can choose in the add filter window (English UI names; active/in preparation can vary with the save and calculation state). "Detail choices" is the number of items you choose once more inside the row (e.g. Technical and mental → 16 attributes).

#### Attributes

| Sub-category | Item (English UI) | Input | Detail choices |
|---|---|---|---|
| CA & PA | CA | Number | — |
| CA & PA | PA | Number | — |
| CA & PA | PA − CA | Number | — |
| Goalkeeper | Goalkeeper | Number | 6 |
| Physical | Physical | Number | 5 |
| Technical and mental | Technical and mental | Number | 16 |
| Hidden and other | Hidden and other | Number | 7 |
| Personality | Personality attributes | Number | 8 |
| Personality | Personality type | Pick from list | 59 |
| Game attributes | Game attributes | Number | 25 |

#### Personal

| Sub-category | Item (English UI) | Input | Detail choices |
|---|---|---|---|
| Basic information | Date of birth | Date | — |
| Basic information | Age | Number | — |
| Basic information | Nationality | Country picker | — |
| Basic information | Other nationalities | Country list (several) | — |
| Basic information | Ethnicity | Pick from list | 11 |
| Basic information | Height, weight and squad number | Number | 4 |
| Basic information | Squad number assigned | Yes/No | 2 |
| Name | Name | Text | 4 |
| Name | ID | Number | 3 |
| Name | Has common name | Yes/No | — |
| Language | Language proficiency | Number | 126 |
| Language | Spoken languages | Language list | — |
| Language | native | Language list | — |
| National | International record | Number | 4 |
| National | International retirement | Yes/No | — |
| National | National team membership | Yes/No | — |
| Reputation | Reputation | Number | 3 |
| Continent | Nationality continent | Pick from list | 8 |
| Basic information | Gender | Gender picker | — |
| Role | Role | Role list (contains · does not contain · exactly) | 5 |
| Regen | Regen status | Regen picker | — (may show in preparation) |

#### Contract

| Sub-category | Item (English UI) | Input | Detail choices |
|---|---|---|---|
| Contract information | Club | Club picker | — |
| Contract information | Joined | Date | — |
| Contract information | Job | Pick from list | 5 |
| Contract information | Transfer status | List (contains · does not contain) | 3 |
| Contract information | Our team transfer outlook | 4-level verdict | 4 |
| Contract information | Contract dates | Date | 2 |
| Contract information | Contract months remaining | Number | — |
| Contract terms | Wages | Amount (weekly wage) | — |
| Contract terms | Release fees | Amount | 2 |
| Contract terms | Release clause present | Yes/No | 2 |
| Contract terms | Sell-on percentage (%) | Number | — |
| Contract terms | Sell-on clause club | Club picker | — |
| Market value | Market value | Amount | — |
| Market value | Purchase price | Amount | — |
| Team | Club continent | Pick from list | 8 |
| Team | Club league | League picker | — |
| Team | Club country | Country picker | — |
| Loan | On loan | Yes/No | — |
| Loan | Loan club | Club picker | — |
| Loan | Loan dates | Date | 2 |
| Loan | Wage contribution (%) | Number | — |
| Loan | Can be recalled | Yes/No | — |
| Loan | Loan buyout present | Yes/No | — |
| Loan | Loan buyout fee | Amount | — |
| Offers | Active offers | Yes/No | — |
| Offers | Bidding clubs | Club list | — |
| Offers | Offer type | List (contains · does not contain) | 2 |
| Offers | Highest offer | Amount | — |
| Future contract | Future contract present | Yes/No | — |
| Future contract | Future contract club | Club picker | — |

#### Career

| Sub-category | Item (English UI) | Input | Detail choices |
|---|---|---|---|
| Club history | Career club | Club picker | — |
| Awards | Award history | Award picker | — |
| Award placement count | Award placement count | Number | 4 |

#### Positions & Preferred Moves

| Sub-category | Item (English UI) | Input | Detail choices |
|---|---|---|---|
| Position | Position proficiency | Number | 15 |
| Position | Natural | List (contains · does not contain) | 15 |
| Preferred foot | Preferred foot | Foot picker | — |
| Preferred foot | Foot proficiency | Number | 2 |
| Preferred moves | Preferred moves | List (contains · does not contain) | 52 |

#### Status

| Sub-category | Item (English UI) | Input | Detail choices |
|---|---|---|---|
| Condition & Morale | Condition | Number | 4 |
| Condition & Morale | In-game fitness status | Pick from list | 10 |
| Condition & Morale | Morale | Number | — |
| Injury | Currently injured | Yes/No | — |
| Injury | Injury type | Pick from list | 83 |
| Injury | Injury start date | Date | — |
| Injury | Injury duration | Number | 2 |
| Injury | Injury body part | Pick from list | 13 |
| Injury | Injury stage | Pick from list | 2 |
| Injury | Recurrence-tracked injury | Yes/No | — |
| Unhappiness | Unhappy | Yes/No | — |
| Unhappiness | Unhappiness flag count | Number | — |
| Unhappiness | Unhappiness flag bits (reason names unconfirmed) | List (contains · does not contain) | 64 |
| Interest | Interest status | Interest picker | — |
| Retiring | Retirement planned | Yes/No | — |
| Retiring | Retirement status | Pick from list | 5 |
| Retiring | Retirement dates | Date | 2 |

#### Rating

| Sub-category | Item (English UI) | Input | Detail choices |
|---|---|---|---|
| Current rating | Current rating | Value by position and role | — |
| Growth rating | Growth rating | Value by position and role | — |

#### Relations

| Sub-category | Item (English UI) | Input | Detail choices |
|---|---|---|---|
| Favoured clubs | Favoured clubs | Club list | — |
| Disliked clubs | Disliked clubs | Club list | — |
| Favoured people | Favoured people | Person list | — |
| Disliked people | Disliked people | Person list | — |
| Relationship type | Relationship type | List (contains · does not contain) | 23 |
| Relationship strength | Relationship strength | Relationship strength | — |

> **Note**: the edit items you can choose in bulk edit have **the same names and categories as filters but are fewer in number** (read-only items, ratings, career, etc. are excluded). For the details of the difference see [bulk edit](04_bulk_edit.md).

## 6. Good to know
- Filter conditions are kept **until you close the save**. Shortlist mode and normal search each preserve their own filters separately ([Columns · Shortlist](03_columns_and_shortlist.md)).
- Even with many conditions the calculation runs in the background, so the screen does not freeze. Heavy items such as ratings and our-team transfer outlook take about a second on the first calculation (measured on PC; phone speed was not measured).
- Our team transfer outlook is calculated from **the saved original values**, not from unsaved edits.
