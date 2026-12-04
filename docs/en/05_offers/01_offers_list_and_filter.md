# Offers List · Search · Filters

> **Where**: left menu › **Offers**  
> **Supported versions**: FMM27 saves only (FMM26 saves have no offers table and show a "The offers table cannot be read" notice)

## 1. What this screen is
**Offers** gathers **every transfer and loan offer in progress** in the world of the save you have open into one screen. It shows not only offers your club made or offers that came in for your players, but also **offers passing between AI clubs** (for example, a negotiation where Man City is after an Atalanta player). Information you could only see in the game by opening players one at a time is skimmed here in a single table, and with sorting and filters you can pick out the offers you want and edit them straight from the detail screen.

There are four main things you can do with this menu.

| What you want | Where | Details |
|---|---|---|
| Browse and find offers in progress | This document | — |
| Create a new offer (signing · loan · reserved future contract) | **+ Add offer** | [Adding a new offer](02_add_offer.md) |
| Edit or discard a single offer | The open icon on a row in the list | [Editing offer terms · player contract negotiation](03_offer_and_contract_edit.md) |
| Handle many offers at once | **Bulk edit** | [Bulk offer edit](05_bulk_offer_edit.md) |

## 2. Offers shown in the list · not shown
The list shows only **"offers that have not reached a conclusion yet"**.

| Kind | Content |
|---|---|
| **Shown** | Club negotiation, player negotiation, awaiting confirmation (offers from my club), and confirmed offers waiting to join (join immediately · at end of season · next transfer window opening · when the contract expires) |
| **Not shown** | Rumor/interest stage, offers rejected by the selling club or withdrawn by the buying club, offers refused by the player, offers where joining is finished, offers where the loan has started, offers marked ended |

> An offer you **Discard offer** in the editor is not erased; its record is changed to an "ended" state, so **it disappears from the list once you save.** Before saving it shows as "To be discarded" and you can undo it.

## 3. Layout
![Offers list screen (with offers pending save)](../../images/05_offers/01_offers_list_pending.png)

The screen has the same **left filter panel + right table** structure as the player, staff, and club lists.

| Area (English UI) | Description |
|---|---|
| **Search player or club name** | Live search by player name or selling/offering club name. Both names are searched in one box. |
| **FILTERS** | Condition boxes (AND/OR) and **Add filter** / **Add condition** / **Clear all** |
| **Result 62** | Number of offers matching the current conditions. Tap a column name in the table header to sort. |
| **View pending offers** | Shows only offers you added in the editor and have not saved yet (pending save). Appears only when there are pending offers. |
| **+ Add offer** | Opens the new offer popup |
| **Bulk edit** | Opens the bulk edit sheet for the whole current list |
| **⚙** | Choose the columns shown in the table |

### Table columns
The columns shown by default are, from the left, in this order. Scroll sideways to continue to the right-hand columns.

| Column | Description |
|---|---|
| **Open icon (↗ shape)** | Tap it to open the **offer detail**. Because the player and club names are "navigation links", a dedicated icon for opening the detail is provided. |
| **Player** | Player face · name. Tap the name to go to the **player detail**. If you changed this offer in the editor a yellow pencil is attached, and if you added it a **Pending save** tag is attached. |
| **Age / CA / PA / Position / Nationality** | The player's age · current ability (CA) · potential (PA) · position · nationality |
| **Selling club** | The player's current (selling) club — logo and name. Tap the club to go to the club detail. Empty for free agents. |
| **Offering club** | The club that made the offer (the buyer) |
| **Type** | Transfers / Loan |
| **Amount** | Offered fee. The default sort is this column **descending (amount ▼)**. |
| **Stage** | Progress stage — club negotiation / player negotiation / awaiting confirmation / confirmed |
| **Joining / period** | Joining time or loan period. Confirmed offers with a set date show the date, like `Joins 2027.07.01`. |

## 4. Search · Sort
- **Search box**: typing part of a name is enough. Example: typing `Man City` shows every offer where Manchester City is the selling or offering club. Player names are searched in the same box.
- **Sort**: tap a column name in the table header to sort by it (the result line has a "tap a column title to sort" note), and tap the same column again to flip the direction. Handy for "see the biggest fee offers first" or "see offers involving high-CA players first".
- Search and filters are **applied together**.

## 5. Using filters
Press **Add filter** under **FILTERS** on the left to open the item picker popup. The tabs at the top of the popup are **All / Basic info / Offer / Player info / Club info**, and the **Offer** tab is further divided into type, progress, and amount sub-categories.

![Add filter popup (Korean UI)](../../images/05_offers/01_filter_add_popup_ko.png)

### Available filter items
| Category | Item | Use |
|---|---|---|
| **Basic info** | Player name, club name, selling club, offering club | See only offers involving a particular player or club |
| | **My club involved** | See only offers where I am the buyer or seller |
| | **Free agent · contract expiring** | See only offers to sign free agents (FA) or players whose contracts are expiring |
| **Offer › Type** | Kind | Transfer / Loan |
| **Offer › Progress** | Stage, **Joining method**, **Save status** | View by stage or joining time; separate pending save / saved |
| **Offer › Amount** | Offer amount, ratio (%) | Fee range; range of sell-on clause and wage share ratios |
| **Player info** | Age, nationality, CA, PA, reputation, main position, market value | Filter by the conditions of the target player |
| **Club info** | Reputation, league, country of the selling/offering club | See only offers between clubs of a given league or country |

### Joining method filter
Choosing **Joining method** gives the following options.

![Joining method filter options (Korean UI)](../../images/05_offers/01_filter_join_options_ko.png)

| Option | Meaning |
|---|---|
| **Immediately** | Confirmed offers that will join on the next advancing day |
| **At end of season** | Offers that join on the day the season ends |
| **When contract expires** | Pre-contract (future free agent) offers that join on the day the current contract ends |
| **Next transfer window opening** | Join the day the transfer window opens again |
| **Future** | A bundle of all of the end-of-season, contract-expiry, and next-window options above, **plus confirmed offers with a set date that is later than the game date** |

> **Future contracts seen as "Future"**: some offers, such as a loaned player agreed to move permanently next season, have a joining method stored as "Immediately" but a joining date later than today. Such offers fall under **Future**, not **Immediately**. To see every "reserved transfer coming up" at once, filter by **Joining method = Future**.

![Result filtered by Joining method = Future (Korean UI, 44)](../../images/05_offers/01_filter_future_result_ko.png)

### AND / OR condition boxes
- Conditions **inside the same box** must all be satisfied (AND).
- If you make another box with **Add condition**, **the boxes are OR**.
- A condition row is `item · comparison (e.g. contains) · value`, and the value box shows an input suited to the item (text, pick from a list, numeric range, etc.).

### Filter examples
| What you want | How to build it |
|---|---|
| Only offers involving my club | 1 box — `My club involved` |
| Only transfer offers of 10 million or more | 1 box — `Kind = Transfer` AND `Offer amount ≥ 10,000,000` |
| All reserved transfers coming up | 1 box — `Joining method contains Future` |
| Confirmed offers joining within this transfer window | 1 box — `Stage = Confirmed` AND `Joining method contains Immediately` |
| Offers for young prospects | 1 box — `Age ≤ 21` AND `PA ≥ 150` |
| Offers from English or Spanish clubs | 2 boxes (OR) — `Offering club country = England` / `Offering club country = Spain` |
| Only offers I newly added in the editor | 1 box — `Save status = Pending save`, or the **View pending offers** button |

## 6. ⚙ Column settings
Press **⚙** to turn the columns shown in the table on and off. At first only age, CA, PA, position, and nationality show, and the following columns must be turned on yourself.

- Player **reputation**, **market value**
- The selling club's / offering club's **reputation · league · country**

Column settings use the same shared sheet as the player and club lists. For how to use it, see [Displayed column settings (⚙) and shortlist](../02_players/03_columns_and_shortlist.md).

## 7. Viewing pending offers directly
If you added a new offer in the editor and have not pressed **Save** yet, **View pending offers** appears next to the result line.

1. Press the button and your existing search and filters are set aside for the moment, showing **a list with only the pending-save condition applied**.
2. Press the same button again, press the **×** on the filter row, or when the last pending offer is gone, **you return to the original search and filters.**
3. You can also build the same condition yourself in filters as `Save status = Pending save`.

## 8. Good to know
- This list reads and shows **offers actually stored in the save**. The negotiation outlook you see in the game (minimum acceptable amount, etc.) is shown separately, as **values the editor calculated for reference**, in [Negotiation outlook](04_negotiation_outlook.md).
- If some value cannot be read from the save it is shown as "cannot be calculated", and the editor does not assume it is absent.
- Changes made in the list (new offers · stage changes · discards) all pile up on the **change list** and are written to the save file only when you press **Save**. To undo, use the top **Reset** or the [review changes screen](../00_getting_started/03_edit_and_review.md).
