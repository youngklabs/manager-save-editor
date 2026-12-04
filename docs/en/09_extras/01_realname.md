# Real Names: Clubs · People · Competitions · Stadiums

> **Where**: **Settings** › scroll down › **ADD-ONS** › **Real names › Open**  
> **Supported**: FMM27 (dictionary built in for game 27.1.0) · available in app versions with a work folder

## 1. What it does
It replaces **fictional names** (for example `Casciavit Milano`) of clubs, people, competitions and stadiums, which exist because of licensing, with **real names.** The values before the change are recorded so **Restore** can bring them back. The Settings note reads "Replaces the fictional club, person, competition and stadium names with real names…".

## 2. The window
![Real names window](../../images/09_extras/01_realname_modal.png)

| Area | Content |
|---|---|
| Top | Description · `Dictionary: built in, for game 27.1.0` (the dictionary bundled with the app) |
| **Language** | **Auto (save language)** (follows the save's language) · **Korean** · **English** — which language to use for real names |
| **Apply to** | Toggle **Club · People · Competition · Stadium** (at least one must be on) |
| **Options** | **Skip names that were already changed** · **Reset the skin cache after applying** (only while the game is closed) |
| **changes.txt** | Status line (for example `exists · 461 lines written by the editor · 5 other lines`) |
| **Preview** | Expand with `Tap to view` to see exactly which names change to what |
| Buttons | **Close** · **Restore** · **Apply real names** |

## 3. How each target is applied
| Target | How it is applied |
|---|---|
| **Club · People · Stadium** | **Applied directly to the save (`.fms`)**. Save with the top **Save** |
| **Competition** | Written not to the save but to **`changes.txt`** in the game folder. **The graphics link (Shizuku) must be on** (when off: "Competitions cannot be used while the graphics link is off.") |
| **Milan · Inter** | The game **reverts the names of these two clubs**, so a save change is useless and `changes.txt` handles them — that is why they do not change while the link is off |

## 4. The options in detail
- **Skip names that were already changed** (on by default): changes **only cells that still hold the game's original name**, protecting **names you edited yourself.** Lines already in `changes.txt` are skipped too.
- When off: names you edited and names already real are **all overwritten with dictionary values** (the same `changes.txt` lines are removed and written again).
- **Reset the skin cache after applying**: clears the game's skin cache after applying so new names show at once. Possible **only while the game is closed.**

## 5. Walkthrough
### Step 1. Back up
**Running this applies directly to the save file.** Copy the original `.fms` first. The window warns that names transliterated by rules may be less accurate.

### Step 2. Open → choose targets and options → Preview
**Settings › ADD-ONS › Real names › Open**. Decide the target toggles and check the names that will change in **Preview**. Changing an option recalculates the preview (a few seconds).

### Step 3. Apply real names
A progress display runs (`Reading the save` → `Writing names` → `Saving to the save file` → `Reopening the saved file` …). **Do not close the app until it finishes.**
- If there is nothing to change: "Save: nothing to change (already real names, or skipped because of the options)."
- If already applied: "The save has already been changed."

### Step 4. Check in the game
- Import the save as usual ([Import](../00_getting_started/05_import_fmm27.md)).
- Competition and Milan/Inter names go through `changes.txt`, so **close the game completely and start it again** (the first start takes a long time while the skin cache is rebuilt).

## 6. Undo and cleanup
| Button | Action |
|---|---|
| **Restore** | Restores the values from before applying (history based) |
| **Clean up changes.txt** | Cleans up the lines the editor wrote in `changes.txt` |
| **Repair** | Fixes an inconsistent state (for example a `changes.txt` mismatch) |

## 7. Examples
| Goal | How |
|---|---|
| **Real names for clubs and players only** | Turn on only Club · People in Apply to |
| Keep names I edited | Keep Skip names that were already changed on (default) |
| Real competition names too | Link graphics, then turn on Competition |
| English real names | Language **English** |

## 8. Verification level
Applying to clubs, stadiums and people, and writing `changes.txt`, were tried on a phone. **The game sometimes reverts competition and award names** (including Milan and Inter), and the transliteration accuracy of the dictionary is not 100%. Not verified on every device or game version.
