# Personal Tab: Name · Face · Nationality · Languages · Reputation · International · Roles

> **Where**: **Players** › select a player › **Personal** tab (the second tab)  
> **Supported versions**: FMM26 / FMM27 (the staff detail's Personal tab is the same screen)

## 1. What you can do in this tab
Edit information common to every person: **face photo, first name · surname · common name, date of birth · nationality · ethnicity · height · weight · squad number, other nationalities, languages and proficiency, international record, reputation, and the role card that attaches a manager or coach role to a player**. Retirement and interested clubs are not in this tab but in the [Status tab](12_status_and_recovery.md).

![Personal tab](../../images/02_players/pc_profile.png)

It has a 3-column layout (1 column if the screen is narrow), and input boxes are a numeric `[− value +]`, a text box, or a ▼ selector. Edited values pile up on the change list and are recorded with **Save**.

## 2. Column 1

### 2-1. PICTURE (face photo)
- **Add / Edit / Delete**: register, edit, or delete the face graphic (FMF). If graphics are not linked, the notice "Graphics are not linked. Link them on the start screen to view and edit pictures." appears. → [Graphics linking and editing](../08_settings/02_fmf_graphics_edit.md)

### 2-2. BASIC INFO
| Item | Description |
|---|---|
| **Date of birth** | Pick with a calendar (e.g. 2000-07-21). When you change it, the age below follows. |
| **Age** | Read-only (`auto`). Calculated from the save's current date and the date of birth |
| **Nationality** | Pick a country with the magnifier |
| **Ethnicity** | Named choices (e.g. Northern/Central European). Unknown codes are shown as "Code n" |
| **Height (cm) / Weight (kg)** | Numeric change |
| **Squad number / Preferred number** | Squad number / preferred squad number |

Height, weight, and squad number are shown **only for players** (hidden in the staff detail).

### 2-3. ROLE (role card)
A small card right under basic info. It shows, one line each, **which role records this person has** (player · manager · coach · scout · medical staff), and only the **add · remove · convert role buttons** that fit the state appear. For the player in the picture above (no role), the two buttons **Add manager / Add manager + coach** are shown.

![Role card and languages](../../images/02_players/pc_profile_lower.png)

| Current state | Buttons shown |
|---|---|
| Player (no staff role) | Add manager · Add manager + coach |
| Player + manager | Add coach · Remove manager |
| Player + manager + coach | Remove coach |
| Staff: manager | Add coach · Change to medical staff |
| Staff: manager + coach | Remove coach · Change to medical staff |
| Staff: medical staff | Change to manager · Change to manager + coach |
| Staff (no role) | Add manager · Add manager + coach · Add medical staff |
| Add/remove scout | **Staff only** (possible alongside other roles). Players have no button. |

**Rules and reasons**
- The player qualification (Stats) itself is **never added or removed.** There is no staff→player conversion either. A referee shows only a single `Referee` line on the role card and has no change button.
- **Medical staff and scout are not attached to players.** Because player-scouts and player-medical staff do not exist in game saves. The only roles attached to a player are **manager and manager + coach**.
- **A coach always has a manager record too.** So "Add coach" also creates a manager record if there is none, and while a coach exists the manager alone cannot be removed.
- **The last role cannot be removed.** For people who are not players, the button to remove the last remaining role does not appear at all (because how the game would read a person with neither a role nor player qualification is unknown).
- **If the name is listed in a club or national team slot, the remove and convert buttons are disabled** and a note "In a club/national team slot, so first remove from the post" is attached. First release it in [staff moves](../03_staff/05_contract_transfer_nt.md).
- In saves where the link table verification failed, instead of the scout buttons only "Scouts cannot be added or removed in this save" is shown.
- Pressing a button piles **one "Role" line** on the change list (undoable until saved), and **when you save** the role record is actually created or removed. **The ability of a newly created role is random**; after saving, reopen it and edit it in the Staff tab. Coach aptitude is decided by the manager PA (a rule the game observes).
- For player-staff, the header area has the `Also staff` chip and the `[Player | Staff]` toggle button, and this card lists the roles held, one per line.

**Examples**
| What you want | How |
|---|---|
| Give a veteran near retirement a **coaching qualification** | Player › Personal › **Add manager + coach** → Save → after saving, reopen and check/adjust abilities in the Staff tab → assign to my club's coach slot with [staff moves](../03_staff/05_contract_transfer_nt.md) |
| Turn a former coach into **medical staff** | Staff detail Personal › **Change to medical staff** (must be removed from the post first) |

> **Verification level in the game**: for the added-scout copy (a copy with a scout added to a coach), the game's **load succeeded** and the scout role showing on the staff profile was confirmed on a phone. Removing a scout, long-term play, and the operation of scouting functions were not checked. Adding/converting manager and coach is at the PC verification (re-parse) stage.

## 3. Column 2

### 3-1. NAME
| Item | Description |
|---|---|
| **Name / Surname / Common name** | First name / surname / common name. Choose from the name dictionary with the magnifier or type. The common name is linked with the Koreanization feature and is **saved safely even if the length changes** (reference consistency is checked). |
| **Display name** | Read-only. The name shown in the game (the common name if there is one) |
| **Person ID / UID** | Read-only. **They are different numbers**: Person ID is the internal person number the editor uses, and UID is the value used across the whole game. Confusing the two would edit the wrong record, so the editor excludes both from editing. |

### 3-2. OTHER NATIONALITIES (n/3)
Up to **3** other nationalities. Add with `+ Other nationalities`, and change (magnifier) or delete with **×** on the row. Example: Norwegian nationality + English as other nationality (a dual-national player).

### 3-3. LANGUAGES · FLUENCY (n)
Each row: `[language 🔍] proficiency word [− value +] ×`. The proficiency word (Fluent etc.) changes automatically with the value.
- **The native language is shown with a green dot at the upper right of the name box**, and a `● native` legend is under the card. The native language is always the single one at the top of the list, and a person with no native language has neither the dot nor the legend.
- The native language **cannot be deleted**.
- Because the name box is narrow, language names of 7 or more characters may look cut off (0.4% of real data).
- Add a new language with `+ Add language` (adjust after the default proficiency).

## 4. Column 3

### 4-1. NATIONAL (international)
| Item | Description |
|---|---|
| **Caps / Goals** | Senior international appearances / goals |
| **National team** | The national team (read-only) |
| **U21 caps / U21 goals** | U21 appearances / goals |
| **Retired from intl.** | Whether retired from international duty (Yes/No). Change it when bringing back a player who already retired. |

In the staff detail the title is "International (playing days)" and there are no national team or retirement rows.

### 4-2. REPUTATION (0–10,000)
**Home / Current / World Reputation**. Used in club transfer and negotiation calculations. **If World reputation is larger than the smaller of Home and Current**, a warning line is attached under the card (an awkward combination under the game's rules). For staff this card is shown only when they have a managerial record.

## 5. Usage examples
| What you want | How |
|---|---|
| **Change a name** (real names) | Type it in the Name/Surname magnifier. For bulk conversion see [Extras](../09_extras/01_realname.md) |
| **Make a dual-national player** | `+ Other nationalities` → choose a country (up to 3) |
| **Add a language for a foreigner who cannot speak English** | `+ Add language` → English → raise proficiency |
| **Return to the national team** | Retired from intl. → No, adjust Caps |
| **Raise reputation** | Raise all three Reputation values together so the world > domestic warning does not appear |

## 6. Good to know
- Changing the date of birth **does not change CA or attributes** (only the age changes). For growth by age use [game-style growth](07_engine_growth.md).
- For **length-changing edits** such as name and common name, references (offsets · counts · tables) are checked again at save.
- The game may revert some names (competition and award names, etc.) you changed with Koreanization or real names, so for the detailed limits see [Real names](../09_extras/01_realname.md).
