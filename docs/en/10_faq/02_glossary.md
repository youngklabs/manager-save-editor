# Glossary (CA/PA · UID · Internal Values · Regen)

> **Supported**: FMM26 / FMM27

| Term | Meaning |
|---|---|
| **Current Ability (CA)** | A player's current overall quality (`1~200`), tied to the balance of individual attributes. |
| **Potential Ability (PA)** | The upper limit a player can grow to (`1~200`). |
| **Engine Growth** | A feature that grows attributes naturally toward a target CA using the game engine's real distribution rules and position weights. |
| **Intrinsic Attribute Display** | Some items, such as personality, are stored in the save as raw internal integers (−128 to 127). In **Settings** you choose between the `1~20` converted view and the raw value. Ordinary attributes (technical, physical, mental) appear on the game-style 1–20 scale. |
| **UID** | Unique ID. A number that uniquely identifies people, clubs, competitions and stadiums across the whole game database (also the key for matching face, logo and kit graphics). |
| **Person ID · UID** | Person ID is the person number inside the save; UID is the game-wide person value. **They are different values** and are never interchanged. |
| **Preferred Moves (PPM)** | Play tendencies a player often uses in matches (for example trying through balls, curled shots, beating the offside trap). |
| **Regen / Newgen** | A newcomer the game generates after a player retires. The editor compares with the bundled stock DB and tracks the **regen origin.** |
| **Regen origin** | The original person whose slot a regen inherited. Follows a per-save record. |
| **Shizuku** | A permission relay that lets an app reach Android's `Android/data` folder without root (used for FMF graphics and `changes.txt` real names). |
| **FMF pack** | `.fmf` graphics pack: an archive format that stores face (`faces`), logo (`logos`) and kit (`kits`) images for FMM. |
| **SAF** | Storage Access Framework. Android's standard document picker, used by the editor to open and save `.fms` files safely. |
| **Changes** | Edits that pile up before saving. Check the count with the badge on **Save**, review in **Review changes**, undo with **Reset**. |
| **Save to original** | The button that saves straight into the `.fms` file you opened. |
| **Slot** | A save cell inside the game. Importing creates a **new slot.** |
| **Skin cache (.skc)** | A graphics cache the game builds. Must be cleared after graphics are deleted or replaced for the new look to show. |
| **changes.txt** | A rename list in the game folder. Used for competition and Milan/Inter real names. |
| **Common name** | The name field shown in the game instead of the full name (filled by koreanize method 1). |
| **View scope** | Whether lower teams and women's clubs are shown in the club list. |
| **Tier** | League level (top division = Tier 1). Transfer windows and FFP in competition rules are split by tier. |
| **FFP** | Financial Fair Play. Assessment period · allowed deficit · breach sanctions (points deduction · fine · transfer embargo). |
