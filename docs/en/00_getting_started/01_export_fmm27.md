# Step 1: Export the Save from the Game (FMM27)

> **Where**: In FMM27 › pick a save › **Export Save**  
> **Supported**: FMM26 / FMM27

## 1. Why export
Game saves live in the game's private storage, so other apps cannot read them. The game's **Export Save** writes a `.fms` file to the device's shared Documents folder, and the editor opens that file. The whole flow has four steps:

| Step | Where | What |
|---|---|---|
| ① | Game | **Export Save** |
| ② | Editor | Open the exported `.fms` (**back it up first!**) |
| ③ | Editor | Edit, then **Save** (writes straight into the file you opened) |
| ④ | Game | **Import Save**, then load the **new slot** |

## 2. Walkthrough
### Step 1. Open the game's options menu
Save the game first; unsaved progress is not exported.

![FMM27 options menu](../../images/00_getting_started/00_fmm27_options_menu.png)

### Step 2. Choose the save in Saved Games
Slots are sorted by **most recently played**, and files inside a slot are sorted by save time. Check the slot's date and time to pick the right one.

![FMM27 saved games](../../images/00_getting_started/00_fmm27_saved_games.png)

### Step 3. Export, type a name, confirm
Press **Export**, type a name (for example `my_edit`) and confirm. The name becomes the folder name.

![FMM27 Export Save](../../images/00_getting_started/00_fmm27_export_save.png)

## 3. Where the file goes
```
Internal storage / Documents / Football Manager 27 Mobile / games / <your name> / fmm_save_1.fms
```
- Depending on the device or version there may be extra levels, such as `Documents / Sports Interactive / Football Manager 27 Mobile / normal / games / <name>`. Look for the `games` folder in the editor's file picker.
- The file is normally **`fmm_save_1.fms`** (the manual save). Do not touch `fmm_save_auto.fms` (the game's autosave) or the `export_career_N` folders the game creates itself.
- **Do not rename the file.** The game only recognizes the same file name when you import it again.

## 4. Examples
| Goal | How |
|---|---|
| Edit the state just before a new season | Save in the game at that point → Export |
| Try the same save several times | **Copy the exported folder** to a PC or another folder as a backup, then edit |

## 5. Notes
- After exporting, close the game completely or leave it in the background while you work in the editor (closing it is recommended when graphics are linked).
- If the editor cannot find the folder, see the [FAQ](../10_faq/01_common_errors.md).
- For the edit → import round trip, follow [Step 5](05_import_fmm27.md).
