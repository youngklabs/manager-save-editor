# Club Colours · Kits Tab · National Team Squad Swap

> **Where**: **Club** › select a club › **Colours · Kits** tab / the national team's **Squad swap** tab  
> **Supported versions**: FMM27 (registering kit graphics requires the graphics link)

## 1. Colours · Kits tab
![Colours · Kits tab](../../images/04_clubs/pc_club_kit.png)

A grid of cards.

### CLUB COLOURS (6)
| Item | Description |
|---|---|
| **Home bg / Home text** | Home background color / text color |
| **Away bg / Away text** | Away background color / text color |
| **Third bg (unused) / Third text (unused)** | Third colors (marked `unused` because the game does not use them) |

### KIT HOME / KIT AWAY / KIT THIRD / GK HOME / GK AWAY / GK THIRD
Six kit cards. Home, Away, and Third have a shirt picture at the top and an **Add** (register graphics) button; the three GK cards have colors only. Color items on each card:

| Item | Description |
|---|---|
| **Main / Text / Trim (icon)** | Icon (the small mark used in lists etc.) main color · text color · trim |
| **2D shirt main / pattern / trim** | Main color · pattern color · trim of the shirt on the 2D match screen |
| Number color · 2D match secondary color · 2 unused colors | The remaining color slots |

### Picking a color
Tap a color square for a picker: **saturation/brightness area · hue bar · HEX input · 16 basic colors**.
- Note: "The color may be saved slightly different from the one you pick." — because of the storage format it may be rounded to a nearby color.

### Usage examples
| What you want | How |
|---|---|
| Change the club's main color | Change Home bg/text |
| **Home and away are the same color and hard to tell apart** | Change the away color to a different family |
| Register kit graphics | Add (after FMF linking, see [Shizuku setup](../00_getting_started/06_shizuku_setup.md)) |

Verification level: color editing verified on PC. Basis: the `fmm27_club_kit_colors` analysis. Comparison against the game screen was done only in part.

## 2. National team: Squad swap · Staff assignment
National team details have **Squad swap** in place of Finances · Dynamics · Transfers · Board.

![National team squad swap](../../images/04_clubs/pc_nt_ntswap.png)

Buttons at the top: **Squad swap / Staff assignment**.

### Squad swap (3 columns)
| Column | Description |
|---|---|
| **1. Player slot · 23/40** | The national team's 40 player slots (23 used). Number · name · position · CA. **Empty slots are listed too**. Tap a slot |
| **2. New player** | **Only same-nationality players** are candidates (rule: main nationality = the national team's country). Select with 🔍 |
| **3. Confirm swap** | Summary of the slot · outgoing player · incoming player |

- After confirming, **Add to changes** → Save.
- Choosing an empty slot and putting a new player there makes an **additional call-up**.

### National team staff assignment
You can assign or empty every slot: manager 1 + coaches 5 (0–4) + scouts 3 (5–7) + medical staff 3 (8–10). Picking a slot sets the post to fit the slot. The flow is "1. Slot → 2. New staff → 3. Contract terms".

![National team staff](../../images/04_clubs/pc_nt_staff.png)

### Squad view
The national team Squad tab shows the senior, U21, and U19 teams of the same country and gender together, and the table has a **team** column instead of nationality.

![Family teams merged view](../../images/04_clubs/pc_club_squad_family.png)

### Usage examples
| What you want | How |
|---|---|
| **Call up your ace just before the World Cup** | Squad swap › an empty slot or a weak player's slot › pick a same-nationality ace |
| Replace the national team manager | Staff assignment › manager slot |

## 3. Verification level
Verified on PC. Whether national team squad changes are exactly the same as the game's call-up rules has not been checked.
