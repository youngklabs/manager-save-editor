# Troubleshooting & FAQ

> **Supported**: FMM26 / FMM27

## Q1. I saved my edits, but FMM27 still shows old values!
- **Cause**: **Import Save** in FMM27 creates a **new save slot** rather than overwriting your existing slot.
- **Fix**: Open **Saved Games** and load the **newest slot** created by the import.

## Q2. I cannot see the `Football Manager 27 Mobile` folder in the file picker.
- **Fix**: Tap the top-left menu (≡) in Android's file picker, select internal storage, and browse to `Documents › Sports Interactive › Football Manager 27 Mobile › normal › games`.

## Q3. Shizuku is installed, but `Graphics linked` is not green.
- **Fix**: Make sure Shizuku's service is running, tap **Link graphics** in MSE to grant permission, and verify `.fmf` packs exist in the game folder.

## Q4. Edited/deleted graphics did not update in FMM27.
- **Fix**: Fully force-close FMM27 before applying graphics changes in MSE so the skin cache (`.skc`) can be cleared, then relaunch FMM27.

## Q5. How do I undo mistakes?
- **Before saving**: Tap **Reset** in the top bar or remove individual items inside **Review changes**.
- **After saving**: Restore your pre-edit `.fms` backup copy (or use the built-in Restore button for Real names / Koreanize).
