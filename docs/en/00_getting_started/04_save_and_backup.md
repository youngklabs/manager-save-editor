# Save & Backup Safety Rules

> **Path**: Review Changes Modal › **Save**  
> **Supported**: FMM26 / FMM27

## 1. What You Can Do
Write your reviewed changes safely back into the opened `.fms` file. MSE patches only the exact verified byte ranges (never blind full-file reserialization) and re-parses the output to verify integrity.

## 2. Step-by-Step Guide
### Step 1. Confirm in Review Changes
Double-check all staged values and tap **Save**.

![Review Changes Before Save](../../images/00_getting_started/03_review_changes.png)

### Step 2. Wait for Save Confirmation
Once patching and verification finish, a confirmation appears and the pending change counter resets to `0`.

![Save Complete](../../images/00_getting_started/04_save_complete.png)

## 3. Safety Rules
- **Direct overwrite**: Android SAF writes directly to the `.fms` file you opened. Keep a separate backup copy before major edits (bulk edit, club swap, real names, etc.).
- **Zero-change guarantee**: If no edits are applied, the file remains byte-for-byte identical (same SHA-256).
