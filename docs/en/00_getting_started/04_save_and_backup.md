# Step 4: How Saving Works · Backups · Safety Checks

> **Where**: Review changes › **Save to original**  
> **Supported**: FMM26 / FMM27

## 1. Saving means "overwrite the file you opened"
Android's file picker (SAF) works most safely by **updating the file you opened in place**, so **Save to original** writes **directly into the `.fms` you opened.** There is no separate "Save as".

> **So a backup before opening is essential.** Copy `fmm_save_1.fms` to another folder (a PC or cloud is fine) with a file manager; then you can recover from any problem.

## 2. Safety checks the editor performs
| Stage | What |
|---|---|
| **Patch only what changed** | The file is not rewritten whole; **only the changed bytes** are updated |
| **Checks before writing** | Was the target found · is it inside the file · **do the existing bytes match what was expected** · do patches overlap · do type and range fit. If any fails, **saving stops** |
| **Re-check after writing** | The saved file is **re-read** to confirm the new values and that bytes outside the allowed ranges are unchanged |
| **Unchanged guarantee** | With no changes, the file is identical to the original (same SHA-256) |
| **Length-changing edits** (names, jobs etc.) | Offsets, counts and tables are checked for consistency separately |

## 3. Saving and completion
1. Top **Save** → check old → new in **Review changes**
2. **Save to original** → progress (usually a few seconds)
3. A completion notice appears and the Save badge returns to `0`

![Save complete](../../images/00_getting_started/04_save_complete.png)

- Do not close the app or switch screens while saving. Large saves take longer.
- **Once saving starts it cannot be cancelled** (especially bulk-edit Apply).
- You can keep editing after saving, but you must **import it into the game again** for the changes to take effect ([Step 5](05_import_fmm27.md)).

## 4. Backup habits
| Situation | Recommendation |
|---|---|
| First time opening a save | Copy the original somewhere else |
| **Before big jobs**: bulk edit, club swap, real names, koreanize | Back up the file at that moment again |
| Trying several things | Keep copies in one folder named like `original`, `edit1`, `edit2` |
| Recovery | Copy the backup back under its original name and folder → import it again in the game |

## 5. When saving is blocked
For a save the editor cannot judge as a normal format, existing values that differ from what was expected, writes outside the range and so on, **saving itself is blocked and the reason is shown.** The file is left as it was. If the reason is unclear, retry from your backup.

## 6. Verification level
The SHA-256 equality of unchanged saves and re-parsing of edited files are covered by automated tests. **Automated tests do not replace loading the file in the game**; the verification level of each feature is written at the bottom of that feature's page.
