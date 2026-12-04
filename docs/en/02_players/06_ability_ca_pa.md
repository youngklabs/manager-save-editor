# Attributes Tab: Editing CA · PA and All Attributes

> **Where**: **Players** › select a player › **Attributes** tab (the first tab of the detail)  
> **Supported versions**: FMM26 / FMM27

## 1. What you can do in this tab
Edit the player's **CA (current ability) · PA (potential ability)**, technical, mental, physical, and goalkeeper attributes, hidden attributes, and personality values on one screen with **[−] [value] [+]**. You can also type values directly. Edited values **pile up on the change list** and are written to the save only when you press **Save** at the top right (**Reset** undoes all unsaved changes).

![Attributes tab](../../images/02_players/pc_ability_top.png)

The top band `* Attributes whose in-game value depends on CA` means "attributes with this mark **have a game screen value that depends on CA**" (a dark background row + a small `*` beside the value). In the picture above these are rows like Crossing, Dribbling, and Passing.

## 2. Card by card

### 2-1. ABILITY (1–200)
| Item | Description |
|---|---|
| **Current ability (CA)** | Current ability. 1–200. The key value that decides the player's overall level. |
| **Potential ability (PA)** | Potential ability. 1–200. Used as the growth limit. |

- The **CA/PA boxes** in the header area above are the same as these values, and update immediately when you change them.
- **If you raise only CA and leave individual attributes alone**, the attribute totals may look odd in the game. To grow naturally, use [game-style growth](07_engine_growth.md) below.
- **Directly changing the CA number and "growth" are different functions.** The former changes only the number, and the latter distributes the attributes too, with the game's growth rules.

### 2-2. ENGINE GROWTH
Four buttons: **CA +5 / CA +10 / CA +20 / Full potential**. Press and confirm and game-style growth is applied at once. For details see [Game-style growth](07_engine_growth.md).

### 2-3. PHYSICAL
Pace · Stamina · Strength · Agility. 1–20 each.

### 2-4. TECHNICAL · MENTAL
17 items including Heading · Jumping · Crossing · Dribbling · Passing · Shooting (finishing) · Long shots · Tackling · Technique · Creativity · Decisions · Movement (off the ball) · Positioning · Aggression · Leadership · Unselfishness · Work rate.

### 2-5. GOALKEEPER
Aerial reach · Handling · Kicking · Reflexes · Communication · Throwing. All six are CA-dependent (`*`) attributes. Values are low for outfield players and high for goalkeepers.

![Lower part: physical · goalkeeper · personality](../../images/02_players/pc_ability_bottom.png)

### 2-6. HIDDEN · OTHER
Consistency · Big matches · Injury proneness · Versatility · Flair · Set pieces · Penalties.

### 2-7. PERSONALITY
- 8 values: Adaptability · Ambition · Determination · Loyalty · Pressure · Professionalism · Sportsmanship · Temperament.
- **Game personality (game personality classification)**: the personality name the game calculates from the values above (e.g. Demanding). Tap the magnifier on the right to **choose one of 61 types.** When you choose, the editor finds the values that **change the personality values (and, if needed, the five attributes used for classification) the least** to make that type come out, shows **what changes** in a confirm window like "Demanding: Ambition 18→20 …", and **Apply** puts it on the change list. If the type cannot be made, an info window appears. (Whether the in-game editor works the same way has not been confirmed.)

## 3. How to edit
- **[−] [+]**: change by 1. You can also **type directly** in the value box.
- The allowed range is attributes 1–20, CA/PA 1–200.
- If you change the **attribute display mode** (internal value / 1–20) in Settings, the notation of some boxes (e.g. Communication) follows.
- When you change an attribute, the **summary 3 columns and ratings in the header area above are recalculated immediately.** There is no separate "game displayed value" input box. Only the values stored in the save are edited, and displayed values are calculated automatically.
- Editing one attribute **does not automatically change other attributes.**

## 4. Usage examples
| What you want | How |
|---|---|
| Raise only specific attributes to **make a shooter** | Set Shooting and Composure types to 20. Set CA separately or leave it |
| **Increase a prospect's PA** | Raise PA to 190, and raise CA along with the growth buttons |
| **Turn a goalkeeper into an outfield player** | Lower the GK attributes and raise outfield attributes, then adjust position proficiency in the Positions tab ([Positions](09_position_and_ppm.md)) |
| **Turn a demanding personality into a professional type** | Game personality magnifier → choose the type you want → check the changes in the confirm window and Apply |

## 5. Verification level
| Item | Status |
|---|---|
| CA · PA editing, attribute editing and displayed-value calculation | **Verified in the game** (the edited save was read in the game and displayed values compared) |
| The 8 personality values and classification text | **Verified in the game** (text matched for 11 players) |
| Personality type selection (reverse solving) | Verified on PC only. Match with the in-game editor not confirmed |
| Engine growth buttons | Verified on PC (game load and screen matched for 2 players). Physical is approximate |
