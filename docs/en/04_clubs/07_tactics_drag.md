# Club Tactics Tab: Formation · Shape · Defending · Attacking (with Pitch Dragging)

> **Where**: **Club** › select a club › **Tactics** tab › sub-tabs `Formation / Shape / Defending / Attacking / Set pieces / Captain`  
> **Supported versions**: FMM26 / FMM27  
> Set pieces and captains are covered in the [next document](08_set_pieces_captains.md).

## 0. Who can edit what
| Item | My club | Other clubs (AI) |
|---|---|---|
| Choose formation | Yes | Yes |
| Drag positions around | **Yes** | No ("Drag-moving positions is supported only for my club's tactics") |
| Roles · marking | Yes | Yes (saved role values; if they do not fit the slot, calculated the game's way and shown) |
| Team instructions (shape · defending · attacking) · tactic templates | Yes | **View only** (values not stored in the save, calculated with the same formula as the game) |
| Goalkeeper distribution | Yes | View only |
| Set pieces | Yes | No |
| Captain order | Yes | Yes |

## 1. Formation
![Formation sub-tab](../../images/04_clubs/pc_club_tactics_form.png)

- **Left**: player position dots on the pitch, with the **role abbreviation** inside each dot (the position code if no role is set). The yellow selected dot is the target of the right panel.
- **Right `INSTRUCTIONS: MC`** (the selected position): `Tactical role` chips (e.g. Central midfielder · Deep-lying playmaker · Anchor · Ball-winning Midfielder · Box-to-box Midfielder · Advanced Playmaker · Roaming Playmaker). If no role is chosen: "No role set. The game chooses automatically."
- When you pick a role, the abbreviation in the dot changes (picture: `BWM`), and below it appear **Marking** (`Zonal / Player`), a note on key attributes (e.g. Tackling / Positioning / Aerial / Strength / Decisions), and **Recommended XI** (2 recommended starters that fit that slot).
![Role selection](../../images/04_clubs/pc_club_tactics_role.png)
- Below the pitch, choose the **formation**. Pick from 21 options; changing it rearranges the position dots into the new shape.

### Dragging positions (my club only)
You can **drag** a player chip on the pitch with a finger or mouse to any of the 5 zones.
- Zones: 5 columns × 6 rows (+ 1 SW cell). Front line `FL · ST · FR` (left wing · 3 central cells · right wing), second line `AML · AMC · AMR`, midfield `ML · MC · MR`, holding `DML · DMC · DMR`, defence `DL · DC · DR`, sweeper `SW` (1 central cell).
- When 1–3 players are in the center they are rearranged with **automatic spacing**.
- Pressing near a chip starts a drag instead of scrolling the screen; pressing on empty grass keeps scrolling.
- Note: `You can drag a player to any of the 5 cells (left/right wing, 3 central cells with automatic spacing).`
- For the front-line left and right (`FL`·`FR`) the role list differs from ST (Inside forward · Advanced forward · Pressing forward). Recommended starters also follow: FL → ST/AML slot players, FR → ST/AMR slot players.
- **Verification level**: verified on PC.

## 2. Shape
![Shape sub-tab](../../images/04_clubs/pc_club_tactics_shape.png)

- At the top **TACTICAL STYLE**: 13 tactic template chips — Tiki-Taka · Vertical Tiki-Taka · Control Possession · Gegenpress · Wing Play · Basic · Route One · Fluid Counter-Attack · Direct Counter-Attack · Catenaccio · Low Block · Mid Block · Counter Press. The chip matching the current value is highlighted. Note: "Applying a style sets team instructions and goalkeeper distribution. Formation and roles stay as they are." — **a template changes only team instructions and goalkeeper distribution and leaves formation and roles alone** (my club only).
- **TEAM INSTRUCTIONS › SHAPE**: **Mentality** (`Contain · Defensive · Counter · Balanced · Control · Attacking · Overload`), **Width**, etc. The pitch picture on the left changes with your choice (width = player spacing, mentality = flank advance arrows).

## 3. Defending
![Defending sub-tab](../../images/04_clubs/pc_club_tactics_def.png)

| Team instruction | Choices |
|---|---|
| **Defensive line** | Deep / Balanced / High |
| **Closing down** | Sit back / Own half / All over |
| **Tackling** | Cautious / Normal / Devoted |
| **Offside trap** | No / Yes |
| **Time wasting** | No / Yes |

The left picture changes: line height · pressing range (chevrons) · tackling (ball outline) · offside (flag) · time wasting (clock).

## 4. Attacking
![Attacking sub-tab](../../images/04_clubs/pc_club_tactics_att.png)

| Team instruction | Choices |
|---|---|
| **Final third (crossing)** | Early crosses / Look for overlap |
| **Final third (finishing)** | Shoot on sight / Work into box |
| **Final third (breaking through)** | Run at defence / Through balls |
| **Passing style** | Short / Mixed / Direct / Long |
| **Passing focus** | Left / Centre / Right / Both flanks / Mixed |
| **Goalkeeper distribution** | At the bottom of the Attacking sub-tab |

Left picture: passing focus · type (direction and length of yellow arrows) · goalkeeper distribution (orange arrows).

## 5. How team instructions are stored
- Items like mentality, passing style, and pressing are **mutually exclusive groups**, so only one inside a group is on.
- For individual player instructions, the only item you change on the game screen is **goalkeeper distribution**, so that is the only one edited.
- Some meanings of the per-slot role and marking bytes are hypotheses and have not been checked in the game.
- Saved tactic slots (several stored tactics) are not decoded and not supported.
- The team instruction display for AI clubs is the game's calculation formula ported (matched against the original machine code; the squad-strength input was not compared).

## 6. Usage examples
| What you want | How |
|---|---|
| **Change to a Gegenpress tactic** | Shape › TACTICAL STYLE `Gegenpress` |
| Make the holding midfielder an anchor | Formation › select that dot › `Anchor` |
| **Drag a winger into the ST slot** | Drag the chip and drop it on a central cell |
| High defensive line | Defending › Defensive line `High` + Offside trap `Yes` |
| Unify the formation of all AI clubs | The formation item in [club bulk edit](01_search_filter_bulk.md) |
| Cancel only the tactic changes | Tactic reset (undoes only tactic changes) or the top **Reset** |

## 7. Verification level
Viewing and editing are verified on PC (the structure is a port of REA-based decoding). Tactical effects and AI reactions in the game have not been checked.
