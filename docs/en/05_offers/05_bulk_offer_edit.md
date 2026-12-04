# Bulk Offer Edit (Bulk edit)

> **Where**: **Offers** › **Bulk edit** at the top right  
> **Supported versions**: FMM27 saves only

## 1. What this feature can do
It applies the same edit **to every offer currently shown in the list** at once. After narrowing the targets with filters, you can finish things like "set the stage of all these offers to confirmed", "raise the fee by 10%", or "discard them all" in a few clicks. Before applying, **Preview** lets you check the result per offer, and you commit only if you like it.

| Edit you can make | Description |
|---|---|
| **Change stage** | Changes the progress stage (club negotiation / player negotiation / awaiting confirmation / confirmed) and, for confirmed, the joining time. |
| **Discard offer** | Choose a reason and discard (end) the offer. |
| **Change transfer fee** | **Set** the fee to an amount or **adjust it by %**. |
| **Set percentage (%)** | Sets the sell-on clause ratio (transfers) / wage share ratio (loans). |

## 2. Decide the targets first
- The targets are **the whole list at the moment you pressed Bulk edit**. The count is fixed and shown above the sheet, like `Targets · whole current list, 61 offers (fixed)`.
- So **first narrow the list to only the offers you want with search and filters**, and then open Bulk edit. ([List · Search · Filters](01_offers_list_and_filter.md))
- Offers that are **skipped without being edited**: **new offers not saved yet** (pending save), and offers already **to be discarded**.
- If an edit **cannot be applied to that offer** (e.g. changing a loan offer to "player negotiation"), only that offer is **skipped**. The preview reports it as "skipped N".

## 3. Layout
![Offer bulk edit sheet](../../images/05_offers/02_offer_bulk_dialog.png)

| Area (English UI) | Description |
|---|---|
| **Targets …** | Number of targets (fixed). "Operations run from top to bottom using current unsaved values." — the edit items run in order from top to bottom, based on the **current unsaved values**. |
| **Quick buttons** | Buttons that add four commonly used edits at once |
| **Edit items** + **+ Add item** | The area where you choose items yourself and stack several |
| **Cancel / Preview / Apply changes** | Cancel / preview / apply. **Apply changes** is active only when the preview has items that change. |

### 3-1. Quick buttons
| Row | Button | Effect |
|---|---|---|
| **Stage** | **Club agreed (negotiating contract)** | Treats the clubs as agreed and raises to **Player negotiation** |
| | **Confirmed (immediate)** | Raises to **confirmed + immediate joining** |
| **Discard** | **Selling club rejects** | Discards as rejected by the selling club |
| | **Offering club withdraws** | Discards as withdrawn by the offering club |

When you press a quick button the matching edit is added and **the preview is calculated right away** (you must still press **Apply changes** separately to apply). To see the quick buttons again on the preview screen, press **Show quick buttons**; to build items yourself, press **+ Add item**.

### 3-2. Adding items yourself (+ Add item)
Press **+ Add item** and choose items in the **Choose fields to edit** popup. You can add the same item several times or mix different items, and set the value beside each row.

| Item | Input | Notes |
|---|---|---|
| **Change stage** | Choose a stage. If **Confirmed**, also choose the joining time (Immediately / At end of season / When contract expires / Next transfer window opening) | A stage that does not fit the kind of offer skips just that offer (loan → player negotiation, free agent → club negotiation, etc.) |
| **Discard offer** | Reason: Selling club rejects / Offering club withdraws / Just discard | Skipped if the reason cannot be used at that offer's current stage |
| **Change transfer fee** | **Set amount** or **Adjust by %** (e.g. +10, −20) | Applies **to transfer offers only**; loans are skipped. Adjustment ranges from −90% to +500% |
| **Set percentage (%)** | 0–100 | Sell-on clause ratio for transfers, wage share ratio for loans |

## 4. Preview → Apply
1. Press **Preview** and the calculation starts (it may take a few seconds in a save with many offers).
2. Above the result, a summary `N changed · M fields · K unchanged · S skipped` appears (offers changing · fields changing · no change · skipped). If nothing changes, "No offers will be changed." is shown and **Apply changes** is disabled.
3. The list below can be viewed in two ways.
   - **By item**: grouped by edit item like `▼ Change stage (12)`, listing `player name · old value → new value`
   - **View by offer**: shows, per offer, which items change and how
4. The search box (**Search preview**) lets you find player and club names within the preview results.
5. If it looks fine, press **Apply changes**. It piles up in the change list as one `Bulk edit offers (N)` entry and, like other edits, must be saved with **Save** to be written to the save.
6. If you do not like it, just close with **Cancel** and nothing changes.

> If you edit items before previewing, the earlier preview is cleared and must be recalculated. This is a safeguard so the preview just before applying never disagrees with the actual result.

## 5. Usage examples
| What you want | Steps |
|---|---|
| **Remove all reserved transfers between AI clubs** | Filter `Joining method contains Future` AND exclude `My club involved` → Bulk edit → **Discard offer / Just discard** → Preview → Apply |
| **Raise all my signing offers in club negotiation to player negotiation at once** | Filter `My club involved` AND `Stage = Club negotiation` → Bulk edit → **Club agreed (negotiating contract)** |
| **Push this window's confirmed offers to join at the end of the season** | Filter `Stage = Confirmed` AND `Joining method = Immediately` → **Change stage / Confirmed / At end of season** |
| **Cut the fee of my signing offers by 10%** | Filter `My club involved` AND `Kind = Transfer` → **Change transfer fee / Adjust by % / −10** |
| **Unify all sell-on clauses at 15%** | Pick targets with filters → **Set percentage (%) = 15** |
| **Lower only the offers with too-high fees at once** | Filter `Offer amount ≥ 100,000,000` → **Change transfer fee / Adjust by % / −30** |

## 6. Things to watch
- **Offers involving my club are also included in the targets.** Before handling all offers at once, be sure to check inclusion and exclusion with the **`My club involved`** filter. My club's offers are linked to inbox news, so even if you change the stage, news text already stacked stays as it is.
- **Bulk discards are hard to undo.** Before saving you can undo with **Reset** or the review changes screen, but after saving they disappear from the list and there is no restore function. Always look at the preview, and back up important saves before proceeding.
- The rule by which the editor prevents a combination that overlaps another offer the offering club already made for the same player works **when adding a new offer or changing the offering club**. Bulk edit's stage, amount, and ratio edits do not change the offering club, so this rule does not apply.
- Bulk edit works the same way as [player bulk edit](../02_players/04_bulk_edit.md). Reading the player side's explanation together makes it easier to understand.
