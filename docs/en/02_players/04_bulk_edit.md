# Player Bulk Edit

> **Where**: **Players** › **Bulk edit** on the result line  
> **Supported versions**: FMM26 / FMM27

> ⚠ **Know this first — in player bulk edit, "apply = save".** Unlike normal editing, where changes pile up on the change list and are saved later with **Save**, pressing **Apply changes** and confirming once more **immediately overwrites the original save file and saves**. Once saving starts it cannot be canceled, and there is no function inside the app to undo it. **Always back up important saves**, and apply only after checking the preview.

## 1. What this feature can do
It applies the same edit **to every player currently in the list** at once. Jobs like "contract +1 year", "CA +10", "clear injury", "age −3" for thousands of players take a few clicks. Before applying, you check the result in **Preview**.

## 2. Decide the targets first
- The targets are **the whole list at the moment you pressed Bulk edit**. The **count is fixed** and shown above the sheet, like `Targets · whole current list, 38520 player(s) (fixed)`. There is no function to choose only some with checkboxes.
- So **first leave only the targets with filters** and then open Bulk edit. ([Filters](02_filter_and_or.md))
- To change **only some players** → put just those players on the shortlist (★) and run it in **My shortlist** mode. ([Shortlist](03_columns_and_shortlist.md))
- If the result is 0, Bulk edit is disabled.
- If the edit state changes after you open the sheet (e.g. you edit a value elsewhere), the preview is blocked with "Please reopen the window". This is a safeguard to keep the targets from drifting.

## 3. Sheet layout

![Bulk edit sheet](../../images/02_players/pc_filter_06_bulk_sheet.png)

| Area | Description |
|---|---|
| **Targets …** | Number of targets (fixed). "Calculated from the top using unsaved edit values." — items are calculated **in order from top to bottom**, based on the **current unsaved values**. |
| **Quick buttons** | 18 commonly used edits (§4) |
| **Edit items** + **+ Add item** | The area where you choose items yourself and stack several |
| **Cancel / Preview / Apply changes** | Close / preview / apply. **Apply changes** is active only when there is a preview, no errors, and at least one player changes. |

## 4. Quick buttons (18)
Pressing one adds that edit and **the preview is calculated right away** (applying is separate). After previewing, the buttons fold up and can be expanded again with **Show quick buttons**.

| Row | Button | What it does |
|---|---|---|
| Contract | **+1 yr / +3 yr / +5 yr extension** | Extend the contract expiry by 1, 3, 5 years |
| Age | **−1 yr / −3 yr / −5 yr** | Reduce age. **Only the date of birth moves; CA and attributes do not change.** |
| Recovery | **Refill condition & morale** | Refill condition and morale (4 internal operations) |
| | **Clear injury** | Clear the current injury |
| | **Clear complaints** | Clear unhappiness |
| | **Full recovery** | Recovery items such as condition, morale, injury, and unhappiness at once (6 internal operations; check per-item results in the preview) |
| Growth | **+5 / +10 / +20 / Full potential** | Raise CA with the game-style growth model and redistribute attributes. Physical is approximate and a note is attached. |
| Other | **Cancel international retirement** | Cancel international retirement |
| | **Cancel retirement schedule** | Cancel the planned retirement |
| | **Clear all interested clubs** | Clear all interested clubs |
| | **Clear all preferred moves** | Clear all preferred moves |

## 5. Adding items yourself (+ Add item)
**① Choosing the item** — a 3-column window of category › sub-category › item, the same way as filters.

![Item picker window](../../images/02_players/pc_bulk_01_item_picker.png)

The categories are **Attributes / Personal / Contract / Positions & Preferred Moves / Status / Relations**. There are no ratings, career, or read-only values. In personal info, **squad number, preferred squad number, and ethnicity were deliberately left out**, and **role is not a bulk edit target** (adding and removing roles is done one person at a time in the player detail Personal tab).

**② Setting the item** — the setting boxes differ by kind of item.

![Item setting window (CA)](../../images/02_players/pc_bulk_03_item_edit.png)

| Kind of item | Setting boxes |
|---|---|
| **Number** (attributes · personality · reputation · height · weight · foot · caps · position · condition · morale) | Method **change from existing value / set value** · value · (for change) **lower and upper limits** · allowed range note (e.g. CA 1–200) |
| **Amount** (wage · release fee) | Method · value (shown in the currency unit) · (for change) lower and upper limits |
| **Yes/No** (international retirement) | Yes / No |
| **Date** (contract expiry · date of birth) | Set: pick a date / Change: a number + years · months · days, lower and upper limit dates. A nonexistent date (e.g. Feb 30) is adjusted to the last day of that month. **A player with no date is an error.** |
| **Age** | A set age or ± years. Only the date of birth moves. |
| **Language** | Choose a language + proficiency. A language not known starts from 0, **0 or below removes it**, **a native language cannot be removed (error)** |
| **4 relations** (favoured/disliked clubs · people) | Add/remove · choose the target · (add) strength · (people) type. If the same target is in the **opposite relation**, that one is removed and moved to this relation. |
| **Interested clubs / Other nationalities / Preferred moves** | Add/remove · choose club/country/preferred move |
| **Clear · empty** (injury · unhappiness · planned retirement · all interested clubs · all preferred moves) | No setting boxes. Applies "only to players where the condition applies" |

The edit items pile up as rows in **Edit items** (`path · summary · edit · delete`), and you can mix several of the same item.

![Item row](../../images/02_players/pc_bulk_02_item_row.png)

## 6. Preview → Apply → Save
1. **Preview**: calculates the result (a few seconds for tens of thousands of players).
2. Summary line: `Changed N · Changed items N · Unchanged N · Skipped N · Errors N`. **If any player has CA over PA, a warning is added** (`Players with CA exceeding PA: N`).
3. **If there is even one error you cannot apply.** Fix the item, or try again with a list that leaves those players out.
4. View switch: **By item** — for each operation the number of results (newly added · value updated · moved from opposite relation · removed · cleared · changed · hit the upper/lower limit · no change · skipped · error) and sample players (3 changed · 5 errors) / **By player** — up to 60 players. **Search preview** searches names within the result.
5. **Apply changes** → confirm dialog ("The changes for N players and any existing pending changes will be saved by overwriting the original file… Once saving starts it cannot be canceled.") → **Save and apply**.
6. After a progress screen (preparing save → saving changes → applying the saved file), the notice "Saved the changes for N players and applied them to the editor." appears.
7. If you cancel at the save step, the notice "The changes are pending. Save again with the usual save button." appears, and the changes stay pending like normal edits.

It is **all succeed or none applied**. It is checked again just before applying, and if there is a mismatch nothing is changed; if it fails, the state is restored.

## 7. Usage examples
| What you want | Steps |
|---|---|
| **Contract +2 years for my whole squad** | Filter `Club = my team` → Bulk edit → Contract › Contract expiry › change +2 years (or +1 yr twice) |
| **Fully heal all injured players** | Filter `Injured = Yes` → **Clear injury** |
| **Cancel retirement for players due to retire** | Filter `Retirement planned = Yes` → **Cancel retirement schedule** |
| **Make veterans younger** | Filter `Age at least 34` → **−3 yr** (CA unchanged, only date of birth moves) |
| **CA +10 for just 10 shortlisted players** | ★ the 10 → My shortlist → Bulk edit → **Growth +10** |
| **Raise prospect PA** | Filter `PA at most 130 AND Age at most 19` → Attributes › PA › change +20, **upper limit 200** |
| **Lower high wages** | Filter `Wage at least …` → Contract › Wages › **amount change** (e.g. −50,000), setting a lower limit so it does not drop too far |

## 8. Things to watch
- **Back up before saving** is recommended (apply = save, no undo). If you need to preserve the original, first follow the editor's [Save and backup](../00_getting_started/04_save_and_backup.md) guide.
- In the actual re-parse verification on the sample save (re-reading after applying and comparing values) 0 mismatches were found, but **no case of a bulk-edited file loaded in the game is on record yet.** At first, try it on a small target (shortlist).
- The **physical increase** of the growth quick buttons is **approximate**. It may differ from the result when the game actually grows the player.
- There is **no deletion of past injury history** (the save has no per-injury history). Only clearing the current injury is supported.
- Offers [bulk edit](../05_offers/05_bulk_offer_edit.md) uses an "apply then Save" method, so **it behaves differently.** Do not mix them up.
