# Step 5: Import the Edited Save Back into the Game (FMM27)

> **Where**: FMM27 main menu › **Load other game** › **Import**  
> **Supported**: FMM26 / FMM27

## 1. Three key rules
1. The folder and file you import must be the **game-exported folder with the same file name** (`fmm_save_1.fms`). A renamed file is not recognized.
2. Importing does not overwrite the old slot; it creates a **new slot**. You must **open the new slot** to see your edits.
3. In some cases the game reads its folder list **when the app starts**; if the file you just changed does not show, you may need to restart the game.

## 2. Walkthrough
### Step 1. Finish saving in the editor
Finish with **Save to original** as in [Step 4](04_save_and_backup.md). The file the editor opened must be `fmm_save_1.fms` in a folder the game exported.

### Step 2. Import in the game
On the game's saved-games screen, choose import.

![FMM27 saved games](../../images/00_getting_started/00_fmm27_saved_games.png)

Pick the folder card, press **Import** and confirm.

![FMM27 import](../../images/00_getting_started/04_fmm27_import_save.png)

- The slot grid may **take a few seconds to draw**. Wait even if it looks empty.
- Some screens need the import button twice (the first tap may only select).

### Step 3. Load the new slot
After importing, in the **new slot** (shown as the first file's club card of the folder) choose the file row and press **Load**. The first tap often only selects; the second loads.

### Step 4. Check that the edits arrived
Check the edited player ability, club budget, job and so on in the game.

![Check the edit](../../images/02_players/03_fmm27_player_profile.png)

## 3. Common mistakes
| Symptom | Cause · fix |
|---|---|
| **Old values still there** | You opened an old slot → open the **most recently created new slot** |
| Folder missing from the import list | Not a game-exported folder (folders you create yourself do not show) → use a folder exported again from the game |
| Updated file does not arrive | Wrong file name, or the game did not re-read the folder → check the name and restart the game |
| Game acts oddly after loading | See the [FAQ](../10_faq/01_common_errors.md); recover from your backup |

## 4. After graphics or real-name changes
If you changed faces, logos, kits (`.fmf`) or competition real names (`changes.txt`), **close the game completely and start it again** for them to take effect. The first start can take a long time while the skin cache is rebuilt.

## 5. Cleaning up slots
You may delete leftover test slots inside the game. Before deleting, load the slot and check that it is the right one by a **marker you set (a date etc.)**. Do not touch the `export_career_N` folders the game creates.
