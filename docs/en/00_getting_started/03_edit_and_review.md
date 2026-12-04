# Step 3: Edit · Review Changes · Undo

> **Where**: Top bar, right side: **Reset** · **Save (with change-count badge)**  
> **Supported**: FMM26 / FMM27

## 1. Core idea: changes pile up, then you save once
Most edits are **not written to the file immediately; they pile up in a change list.** The number badge beside **Save** (for example `Save 1`) is the count. Before saving you can see what will change, and undo what you do not want.

> **Exception**: some bulk operations (**Apply in player, club and staff bulk edit**) save to the original **right after the confirmation dialog**. Read the note on each bulk-edit screen.

## 2. Top-bar buttons
| Button | Action |
|---|---|
| **Save** + badge | Enabled when there is at least 1 change. Opens the **Review changes** window |
| **Reset** | Opens the **Reset changes** window (§4) |
| `←` `→` | Previous / next screen |
| `맨 시티 · 2026.08.22` | My club · game date |
| **Link graphics** | [Graphics link](06_shizuku_setup.md) status |

## 3. Review changes (check before saving)
Pressing **Save** does not save at once; the review window opens first.

![Review changes](../../images/00_getting_started/pc_review_changes.png)

- Each row shows `target · item` and **old value → new value** (in the picture: `Erling Haaland · CA 187 → 186`).
- Two buttons: **Close** (close, nothing saved) · **Save to original** (save into the file you opened).
- You **cannot cancel individual items in this window.** To undo, press **Close** and use Reset (§4), or edit the value again.
- When saving finishes, the Save badge returns to `0` and a completion notice appears ([Step 4](04_save_and_backup.md)).

## 4. Reset: undo before saving
**Reset** opens the list of unsaved changes.

![Reset changes](../../images/00_getting_started/pc_reset_changes.png)

| Button | Action |
|---|---|
| **Undo** on each row | Undoes **that one change** |
| **Reset all** | Undoes everything. "Actions such as transfers and loans are undone as a whole." |

If every change is undone, the file is **byte-for-byte identical** to the original (an unchanged export is built to have the same SHA-256 as the original).

## 5. Examples
| Goal | How |
|---|---|
| **Cancel one accidental edit** | Reset › **Undo** on that row |
| Throw away today's work | Reset › **Reset all** |
| Edit across several menus, save once | Keep editing → **Save** → check the list → **Save to original** |
| Cancel one transfer | Reset › Undo on that transfer row (its attached changes are undone together) |

## 6. Notes
- When you edit the same item several times, how the list merges the rows can differ by item; always check old → new values in Review changes before saving.
- If Save is disabled after undoing everything, that is normal.
- After saving, Reset cannot undo. Recover from a backup ([Step 4](04_save_and_backup.md)).
