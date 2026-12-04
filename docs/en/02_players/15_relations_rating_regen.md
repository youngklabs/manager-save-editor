# Relations Tab · Rating Tab · Regen Origin

> **Where**: **Players** › select a player › **Relations** tab / **Rating** tab  
> **Supported versions**: FMM26 / FMM27 (the Relations tab in staff and referee details is the same screen)

## 1. Relations tab — favoured/disliked clubs and people
### 1-1. What you can do
See the player's **favoured clubs · disliked clubs · favoured people · disliked people**, and change the relationship level and type, or add and remove them. It is information that affects the player's transfer wishes, unhappiness, and settling-in judgments.

![Relations tab](../../images/02_players/pc_relations.png)

Top note: "The number on the right is the relationship level (0–100, favourite clubs 1–100). Tap a name to search and change it."

### 1-2. Four cards (2×2)
| Card | One row | Notes |
|---|---|---|
| **FAVOURED CLUBS** | `[club 🔍] [− level +] ×` | Level **1–100** |
| **DISLIKED CLUBS** | Same | Level 0–100 |
| **FAVOURED PEOPLE** | `[person 🔍] [type ▼] [− level +] ×` | Types: Relative · Friend · Gets on well with · staff colleague · mentor, etc. |
| **DISLIKED PEOPLE** | Same | Choose a negative type |

- Tap the name box to **search and change** the club/person. Add with dotted buttons such as `+ Add Favoured clubs`, delete with **×**. `None` when empty.
- A relation whose target is not in the save shows a number in the name place like `Person #-1` (the first row in the picture above).
- When adding relations through bulk edit, if the same target is in the **opposite relation**, that one is removed and moved to this relation.
- **Examples**
  | What you want | How |
  |---|---|
  | Make the player **like our club** to ease negotiation | Add our club to FAVOURED CLUBS, level 80 or higher |
  | Make the player **dislike** a move to a rival club | Add that club to DISLIKED CLUBS |
  | Set up brother players | Add the other player to FAVOURED PEOPLE → type Relative, level 100 |
- Limits: the meaning of some club relation codes and negative (type 2) text is not fully decoded, so only readable types are shown on screen. Relation editing is at the PC verification stage.
- To add or remove for many players at once, use the four **Relations** items of [bulk edit](04_bulk_edit.md).

## 2. Rating tab — fit by position and role (read-only)
### 2-1. Screen
![Rating tab](../../images/02_players/pc_rating.png)

- **Left POSITION MAP**: each position box shows that position's **rating (%)** as a color (GK · SW · DL · DML · ML · AML … ST). The selected position has an emphasized border.
- **Right card (selected position)**: a ranking of **scores by role** at that position. Example: Striker: 1. Poacher 93.97% / 2. Advanced Forward 91.25% / 3. Target Forward …
- **Tap a position box** and the right card switches to that position's role list.
- Colors: **very good = green · good = light green · below standard = orange**. A value with no color band is white, and a missing value is gray (these two are not in the legend).
- If you turn on **Max growth** in the header area, a **"based on max growth"** tag is attached beside the map title and the scores become the expected scores after growth.
- The values are the calculation of the **editor's own model** (checked by comparing about 5,000 scores), and may be empty until the calculation finishes right after opening a save.

### 2-2. Usage
| What you want | How |
|---|---|
| Find the **role that suits** a player | Main position box → check the 1st–3rd roles on the right |
| What role they become after growing | Turn on Max growth and check the same screen |
| Find **players with a high score for a specific role** with a filter | Filter Rating › Current/Growth rating, choose position → role ([Filters](02_filter_and_or.md)) |

## 3. Checking the regen origin
- For a **regen player** (a player the game created from the information of a retired player), a blue **"(Regen origin) …"** box in the header area name row shows the **original player**. Normal players do not have it.
- MSE has a **regen origin index** based on the game's stock DB **built into** the app. When a save is first opened it is matched against this index to find the regen origin, and afterwards it follows the **per-save world record**, so the origin information is kept even if you edit the player's name, attributes, or birth year.
- If the save you first open already has regen players and an external DB patch has been applied, some origins may not be found.
- To gather only regen players, use the filter Personal › Regen item (active once the index is ready). For the regen index version and updates see [Settings › Regen origin DB](../08_settings/03_regen_index_and_update.md).
- **Limits**: some rules of the regen origin record (such as the slot's first-owner basis) have not been finished being compared against the game.
