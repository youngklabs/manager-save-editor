# View · Replace · Delete Face, Logo and Kit Graphics (.fmf)

> **Where**: Top bar **Link graphics / Graphics linked** → after linking: player **Personal** (face) · club **Info** (logo) · club **Kits** · competition header (logo)  
> **Supported**: Android + **Shizuku** required (cannot link on the PC screen)

## 1. What it does
It reads the `.fmf` graphics packs (**faces · logos · kits**) in the game folder (`Android/data/com.netflix.NGP.FootballManagerMobile/files`) so the editor shows **real faces, logos and kits**, and lets you replace (Add / Edit) or delete (Delete) them. How to link is in [Shizuku setup](../00_getting_started/06_shizuku_setup.md).

Without linking, the rest of the editor (values, contracts, transfers, tactics …) **works fully**; only graphics show as default icons.

## 2. Pack recognition rules
- **File names and locations do not matter.** Every `.fmf` in the game folder is classified by its contents as a face, logo or kit pack.
- If there are two or more of the same kind, **only the largest pack** is used and the rest are marked `not used`.
- **Generated-face packs** (faces the game generates) are recognized but not used.
- **Packs whose structure cannot be confirmed are read-only** and never modified. If no pack exists, that graphic simply does not show and other features are unaffected.
- If you have no pack, get one with **Download graphics packs (link)** in Settings.

## 3. Where you change what
| Target | Where | What you can do |
|---|---|---|
| Player/staff **face** | Detail › **Personal** › PICTURE card | Add / Edit / Delete |
| Club **logo** | Club › **Info** › CLUB LOGO card | Add / Edit / Delete (national teams use a fixed flag) |
| Club **kit** | Club › **Colours · Kits** | Add / replace / delete kits |
| Competition **logo** | Competition header | Replace / delete |

![Club kit graphics edit](../../images/04_clubs/04_club_kits.png)

- **Add / Edit**: choose a new PNG image on the device to replace it. The change is not written to the pack at once; it is queued.
- **Delete**: removes an image you added so the game's **built-in/default image** shows.

## 4. Apply order and the skin cache
1. Change several graphics.
2. Apply them in one go from the banner at the bottom.
3. **If there are deletions**, the game's generated **skin cache (.skc)** must also be cleared so the new look appears. When the game is **fully closed**, the editor cleans only the allowed cache paths.
4. Start the game again. The first start, which rebuilds the cache, can take a long time.

## 5. Examples
| Goal | How |
|---|---|
| **Change my club's logo** | Club Info › CLUB LOGO › Edit → choose PNG → apply |
| Put a photo on a player | Player Personal › PICTURE › Add |
| Restore an odd kit to default | Delete in Kits → apply (game closed) |

## 6. Notes
- **Fully close the game app** before applying (swipe it away in recent apps). If it is running, cache cleanup and `.fmf` writes can conflict.
- **Regen players** use faces the game generates, so replacing a `.fmf` face does not apply to them.
- Non-standard packs with a different structure are not modified, for safety.
- Verification level: reading, replacing, deleting and cache cleanup were confirmed in some cases on a phone; not verified on every pack or device.
