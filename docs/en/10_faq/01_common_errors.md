# FAQ · Troubleshooting

> **Supported**: FMM26 / FMM27  
> Organized by symptom: **cause → check → fix**.

## A. Opening · saving

### Q1. I edited and saved, but the game still shows the old values
- **Cause**: when you import, the game does not overwrite the old slot; it creates a **new slot.** Opening the old slot shows the pre-edit data.
- **Fix**: after importing, load the file from the **most recently created new slot** (the first file's club card of the folder). [Import guide](../00_getting_started/05_import_fmm27.md)
- Importing the same folder again creates yet another new slot; the old slot keeps its old content.

### Q2. My folder is missing from the game's import list / the updated file does not arrive
- **Cause 1**: the game shows **only folders it exported itself.** A folder you created may not show.
- **Cause 2**: the **file name changed** (it is not `fmm_save_1.fms`).
- **Cause 3**: the game read its folder list **when the app started.**
- **Fix**: use a folder exported by the game, overwrite while keeping the file name, and restart the game once if it still does not show.

### Q3. I cannot see the `Football Manager 27 Mobile` folder in the file picker (SAF)
- **Cause**: Android's picker first shows a "Recent files" screen.
- **Fix**: in the ≡ menu at the top left choose the device's **internal storage** and go to `Documents › (Sports Interactive ›) Football Manager 27 Mobile › (normal ›) games › <exported folder>`. [Step 2](../00_getting_started/02_open_save.md)

### Q4. An error appears when opening a save, or saving is blocked
- **Cause**: a damaged file, an **unsupported format**, existing values that differ from what was expected, and so on. The editor stops reading and saving for safety (the file is not changed).
- **Fix**: try a file freshly exported from the game. If **LOADED DATA** in Overview shows 0, reading failed. If it keeps happening, use your original backup. [Safety checks](../00_getting_started/04_save_and_backup.md)

### Q5. Does saving change the original right away? How do I back up?
- Yes. It **writes straight into the `.fms` you opened.** Copy the file to another folder before opening it. To recover, copy it back under its original name.

### Q6. I made a mistake while editing. Can I undo?
- **Before saving**: top **Reset** → **Undo** (one item) per row, or **Reset all.** The Review changes window has no per-item cancel, so press **Close** and use Reset. [Step 3](../00_getting_started/03_edit_and_review.md)
- **After saving**: recover from the backup file. Real names and koreanize are undone with **Restore / 원복** in each window.
- **Exception**: bulk-edit **Apply** saves to the original right after the confirmation dialog (it cannot be cancelled).

## B. Problems in the game

### Q7. The game will not open the edited save / shows an error
1. If you made big changes (job change, club swap, bulk edit) in one go, **split them up** and retry.
2. Check you did not set **CA > PA** or exceed ranges (the exact effect of the CA/PA rule is not confirmed, so keep CA ≤ PA to be safe).
3. Go back to your backup and apply the changes in smaller pieces.
- The editor runs automatic checks, but **loading in the game cannot be verified automatically**; see the "Verification level" at the bottom of each feature page ([Step 4](../00_getting_started/04_save_and_backup.md)).

### Q8. I changed a value but nothing happens in the game
- Many features of this app were verified on PC only and their in-game effect was not checked (see "Verification level" at the bottom of each page). The game may recompute the value (for example attribute total → CA recalculation) or may not read that field.
- Competition rules and prizes of a season in progress use a separate **current-season copy**, so editing only the table may not affect this season ([Prize money](../07_competitions/06_prizes.md)).

### Q9. The game reverts competition and club names
- After real names, the game sometimes reverts the names of **Milan and Inter** and some competitions and awards. Handle them with the graphics link + `changes.txt` and **restart the game completely.** [Real names](../09_extras/01_realname.md)

## C. Graphics (Shizuku)

### Q10. I turned on Shizuku but `Graphics linked` does not light
1. In the Shizuku app check that the service is **Running**
2. In the editor's **Link graphics** window, find the conditions whose **light is off** and fix them one by one
3. If you missed the **Always allow** prompt, press **Link** again
4. Check that `.fmf` packs exist in the game folder (without them the "Graphics packs found" light stays off)
- If you restarted the phone, Shizuku has stopped. Connect to Wi-Fi and just press **Start** in the Shizuku app. [Setup guide](../00_getting_started/06_shizuku_setup.md)

### Q11. I changed or deleted a face/logo/kit but the game did not change
- While the game is running, the skin cache (`.skc`) is not refreshed. **Close the game completely from recent apps**, apply, and start it again. The first start takes a long time while the cache is rebuilt. [Graphics edit](../08_settings/02_fmf_graphics_edit.md)
- The faces of **regen players** are generated by the game, so replacing a `.fmf` does not apply to them.

### Q12. Can I use the editor without graphics?
- Yes. Without Shizuku, `.fms` editing (values, contracts, transfers, tactics, competition rules …) works fully. Only graphics display/editing and competition real names need the link.

## D. Screens · settings

### Q13. The 'Koreanize' menu is missing in Settings
- It shows only when the app language is **Korean.** Set Settings › Language to `한국어`. [Koreanize](../09_extras/02_koreanize.md)

### Q14. Lower teams and women's clubs are missing from the list
- The club list **hides reserve teams and women's clubs** by default (View scope). Set **Show lower teams / Show women's clubs** in the club list to `Yes`. [Club list](../04_clubs/01_search_filter_bulk.md)

### Q15. Money looks odd (weekly or yearly?)
- Check **Currency** and **Wage period** in Settings. The default is `Weekly`; `Yearly` shows weekly × 52. Rates are fixed values. [Settings](../08_settings/01_display_and_units.md)

### Q16. Attributes show strange numbers instead of 1~20
- Check that **Intrinsic attribute display** in Settings is not `Stored value (−128–127)`. Change it to `1~20`.

## E. Other

### Q17. The app is slow / a big job takes long
- Bulk edit, real names and koreanize process tens of thousands of items and can take seconds to tens of seconds. Do not close the app meanwhile. Turning **Keep screen on** on in Settings keeps the screen from going dark.

### Q18. Where do I contact you?
- Use the mail under **ABOUT › Contact** at the bottom of Settings, or the website via the **Manager Save Editor website** link on the right. Include the symptom, the game/app version and which feature you used (a save file can contain personal information, so check before sharing it).
