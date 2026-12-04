# Player List Screen · Name Search · Sorting · Opening Details

> **Where**: left menu › **Players**  
> **Supported versions**: FMM26 / FMM27

## 1. What you can do on this screen
This is the starting point where you **find any player in the save by name, narrow by conditions, sort by column title**, and then tap one player to enter detailed editing. The save has every player (usually 30,000–50,000; the sample save has 38,520). [Bulk edit](04_bulk_edit.md), which applies the same change to many players, conditional filters ([02 Filters](02_filter_and_or.md)), and column editing and the shortlist ([03 Columns · Shortlist](03_columns_and_shortlist.md)) all start from this screen too.

![Player list screen](../../images/02_players/pc_list_players.png)

## 2. Layout

### 2-1. Left panel (search · filters)
| Element | Description |
|---|---|
| **Search players** | **Partial-match** search on first name, surname, and common name. Results shrink immediately as you type. In a save where common-name Koreanization has been applied, you can also search in Korean. |
| **FILTERS** | The condition box area. **Add filter** creates a condition row, and **Add condition** adds an OR box. See [Filters](02_filter_and_or.md) for details. |
| **Clear all** | Clears all filters back to the initial state (one empty box). |
| **Remove condition** | Deletes that whole box. |
| **Hide search** (center handle) | Collapses the left panel and widens the table to the full screen. Good for comparing at a glance when there are many columns. Tap again to expand. |

### 2-2. Result line and table
- Left of the result line: **Result N players** — the number of players matching the current conditions. It updates immediately when you change filters.
- Four buttons on the right of the result line
  | Button | What it does |
  |---|---|
  | **Add all current results to shortlist** | Put every player currently in the list on the shortlist |
  | **Import shortlist** | Load a shortlist file (`.lst`) and turn it into a filter box |
  | **Bulk edit** | Apply the same edit to the whole current list (disabled if the result is 0) |
  | **⚙** | Choose and reorder the columns shown in the table |
- Default table columns: **★ · Name · Age · Nationality · Club · Natural (main position) · Preferred foot · CA · PA · Current rating · Growth Rating**. Columns can be changed in ⚙, and if the screen is narrow a **horizontal scroll** appears under the table.
- In the name cell, a **face photo** appears if graphics are linked, and a **`Also staff` chip** appears for a person who is a player and also has a staff record. In the club cell the club logo (the flag for national teams) is placed before the name, and tapping it goes to that club's screen.

## 3. Step by step

### Step 1. Find by name
In **Search players** type just part of a name like `kane`. Part of the surname or of the given name is fine. Clear it and everyone comes back.

### Step 2. Sort by column title
Tap a table header (`Name`, `Age`, `CA`, `PA` …) to sort by that column, and tap again to switch ascending/descending. The sorted column shows ▼/▲. Example: tap **CA** for descending → the strongest player in the save first. Sorting by **PA** is good for finding high-potential prospects.

### Step 3. Narrow by conditions
**Add filter** → choose a category → choose an item → enter a value. Example: putting `CA at least 150` + `Age at most 23` in one box gives "CA 150 or more and age 23 or under" (AND). For details see [How to use filters](02_filter_and_or.md).

![CA filter row](../../images/02_players/pc_filter_04_row_ca.png)

A row with an empty value gets an orange **Input required** tag, and that row is excluded from the search.

### Step 4. Open a player detail
Tap a row to enter the player detail and edit in 8 tabs (Attributes · Personal · Contract · Career · Positions & Preferred Moves · Status · Relations · Rating). The `←`/`→` at the top move to the previous/next screen, and `Results` returns to the search results. **When you come back, the search term, filters, sort, and scroll position are all kept.** An open player stays as a player-name tab in the tab row at the top, so you can switch between several players while editing.

## 4. Good to know
- The values on this screen are **read-only**. To change a value, open the player detail or use [bulk edit](04_bulk_edit.md).
- The table's **Current rating / Growth Rating** are values the editor calculates with its own model, so they may be empty for a short while (a few seconds to tens of seconds) right after opening a save. Once the calculation finishes they can be used for sorting and filtering.
- The player list shows **only people who have a player record**. People who are only managers, coaches, and so on are in the **Staff** menu ([Staff](../03_staff/01_search_filter.md)). Player-staff appear in both.
- Filters are read-only and do not change the save. What changes the save is detail editing, bulk edit, and **Save**, not the shortlist.
