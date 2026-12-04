# Table Column Editing (⚙) · Shortlist (★) · Shortlist Files (.lst)

> **Where**: **Players** › **⚙** at the right of the result line, **★** at the front of the table, the top chip **My shortlist**  
> **Supported versions**: FMM26 / FMM27

## 1. What this feature can do
- **Column editing (⚙)**: choose the columns shown in the player table from the same categories as filters, adding, removing, and reordering them. The setting is saved and persists next time.
- **Shortlist (★)**: star players of interest to collect them, then view just those players.
- **Shortlist file (.lst)**: load or export the shortlist file the game uses.

## 2. Editing displayed items (⚙)

![Edit displayed items window](../../images/02_players/pc_filter_07_columns_sheet.png)

| Area | Description |
|---|---|
| Item search | Find items by name |
| Category tabs | **Attributes · Personal · Contract · Career · Positions & Preferred Moves · Status · Rating · Relations** — the same categories as the add filter window |
| Left list | Expand a category and tap an item to **add** it (e.g. Goalkeeper, Physical, Technical and mental, Hidden and other, Personality …) |
| **Displayed column order** (right) | The current display order. Per row **↑ ↓** move and **×** delete. The top **★ Name** is fixed and cannot be removed. |
| **Preview** | A preview of the column header row as it will be |
| **Restore defaults** / **Cancel** / **Apply** | Restore defaults / close / apply |

- **Default columns**: ★ · Name · Age · Nationality · Club · Natural · Preferred foot · CA · PA · Current rating · Growth Rating.
- If you add a group item (e.g. Technical and mental), you can choose the detailed attributes inside it (Crossing, Passing …) as columns.
- **Our team transfer outlook** from the Contract category can also be shown as a column (calculated value).
- Example: building a **"prospect scouting table"**: from the default columns remove `Preferred foot` and `Natural`, add `Contract expiry`, `Wage`, `PA − CA`, and `Consistency`, then sort by PA descending.

> The column settings of the **Squad** tab in the club detail (`squadColumns`) are saved in the same settings file.

## 3. Shortlist (★)

### 3-1. Adding and removing
- Tap the **★** at the front of the table to add to the shortlist and the star fills. Tap again to clear.
- **Add all current results to shortlist** on the result line: adds the whole current filter result at once (e.g. everything from `CA at least 160`).
- The shortlist is saved separately **per save (document)**.

### 3-2. Shortlist mode
Tap the **My shortlist** chip at the top to switch to a mode that shows **only the players you added**; the chip name changes to **Search results**, and tapping it goes back.

![Shortlist mode (when empty)](../../images/02_players/pc_filter_08_shortlist_mode.png)

- **Normal search and the shortlist each preserve their own search term, filters, sort, and scroll position.** They do not overwrite each other when you switch modes. (When you first open the shortlist it starts from an empty filter with no conditions.)
- Result line in shortlist mode: **Clear all** (disabled if no players are added; empties it after a confirm dialog) · **Export shortlist** (disabled if no players are added) · **Bulk edit** · **⚙**.
- If you unstar a player in the shortlist, that player drops out of the list, and you can press **undo within 5 seconds**.
- **Bulk edit** used in this mode becomes the way to apply bulk edit **to only some players** (because bulk edit has no checkbox selection and targets the whole list). → [Bulk edit](04_bulk_edit.md)

## 4. Shortlist file (.lst)

### 4-1. Importing (Import shortlist)
1. On the result line in normal search mode, **Import shortlist** → choose a file.
2. From the **player UIDs** in the file, an **`[External shortlist]` box** is created in the filter.
3. Only **players present in the current save** appear in the result. The box shows "found / missing" counts (the same UID appearing several times counts as one person).

Example: open a shortlist exported from the game in another save to see "how many of these players are also in this save".

### 4-2. Exporting (Export shortlist)
1. In shortlist mode, **Export shortlist**.
2. Enter a **file name** (**letters and digits** only).
3. Press **Choose save location** to pick or create a folder. The default start location is `Documents/Football Manager 27 Mobile/shortlists`.
4. If a file with the same name exists, you confirm the overwrite.

What is saved is **the starred players present in the current save**. The way the game loads this file was checked in the game on FMM 27.1.1 (see the analysis records for the exact format).

## 5. Good to know
- Column and shortlist settings do not change the save. Only value edits and bulk edit results need **Save**.
- If you mess up the column settings, **Restore defaults** returns to the default columns.
