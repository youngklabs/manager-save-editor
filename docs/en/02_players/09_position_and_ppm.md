# Positions & Preferred Moves Tab: Positions · Feet · Recommended Roles · Preferred Moves

> **Where**: **Players** › select a player › **Positions & Preferred Moves** tab  
> **Supported versions**: FMM26 / FMM27 (the preferred moves card is shown only in saves where the preferred moves table was read)

## 1. What you can do in this tab
- Change **which positions the player can play and how well** (proficiency) by tapping dots on the position map.
- Edit **left foot and right foot** ability.
- Check the **roles the game recommends**, by reference club (read-only).
- Turn about 50 **preferred moves** (Preferred Moves, e.g. Cuts Inside, Shoots From Distance) on and off.

![Top of the Positions & Preferred Moves tab](../../images/02_players/pc_position.png)

## 2. Position map and proficiency

### 2-1. POSITION MAP
Position dots sit on a green pitch. **Each time you tap a dot**, the proficiency level cycles in the order below.

`None → Awkward → Unconvincing → Competent → Accomplished → Natural (main position) → (back to None)`

| Level | Color (legend) | Rough meaning |
|---|---|---|
| **Natural** | Green | Main position. The number `20` is shown in the dot |
| **Accomplished** | Light green | Skilled |
| **Competent** | Yellow | Capable |
| **Unconvincing** | Orange | Unpolished |
| **Awkward** | Red | Awkward |

- The position dots are **15 positions** such as GK · SW · DL · DC · DR · DML · … · ST.
- **There can be several main positions (Natural)**, and they are reflected as the same dots on the pitch at the right of the header area.

### 2-2. POSITION RATINGS (1–20)
The list on the right is where you edit the 15 positions **directly by number (1–20)**. It handles the same values as tapping the dots, and the main position row ends with a green dot. This side is convenient when you want to enter exact values. Example: to let a striker also play wing, give `Left winger`/`Right winger` around 15.

### 2-3. FEET
**Left foot / Right foot** `1–20`. The picture above is a player with left foot 20 / right foot 11. To make a two-footed player, give both high values. The `Left foot`/`Right foot` display in the header area is the same value.

### 2-4. SUMMARY
Read-only: **Natural** (main position name) and **Main positions** (number of main positions). Updates immediately when you change values.

## 3. GAME RECOMMENDED ROLE — read-only
![Recommended roles and preferred moves](../../images/02_players/pc_position_lower.png)

- It puts the player's **attributes and positions into the game's role score formula** and shows the best-fitting role per position (e.g. Striker → Complete Forward).
- The **My club basis / Own club basis** toggle changes the reference club. The recommendation varies with the reference club's reputation, and `Reference club` shows the current reference club. **My club basis** is the club I manage, and **Own club basis** is the club the player belongs to.
- This recommendation is calculated with the game's original formula, and agreement was confirmed by comparing 4 players against the game screen on a phone. Detailed scores are seen in the [Rating tab](15_relations_rating_regen.md).

## 4. PREFERRED MOVES
- Tap a chip to **turn it on and off**. An on chip has a green border and bold text (in the picture above: Gets Into Opposition Area, Runs The Channels, Places Shots, Plays One-Twos …).
- **The game's preferred moves table must exist** for the same player for this card to appear (in saves without it the card itself is absent).
- Names that are confirmed (about 44) appear as the game's English names, and the rest may appear as `#number`.
- You can change them in bulk with **Clear all preferred moves** or adding/removing preferred moves in bulk edit ([Bulk edit](04_bulk_edit.md)).

## 5. Usage examples
| What you want | How |
|---|---|
| **Use a winger as a centre forward** | Tap the ST dot on the position map up to Natural, or set Striker to 20 in Position Ratings |
| **Let a full-back also handle wing-back** | Set Left/Right wing-back to Accomplished level (around 15) |
| **Goalkeeper only at GK** | GK 20, outfield positions low |
| **Make a two-footed player** | Left foot and Right foot both 18 or higher |
| **Make a dribbling winger** | Turn on `Cuts Inside`, `Runs With Ball Down Left/Right` in Preferred Moves |

## 6. Good to know
- Position proficiency **does not change the player's attributes (CA).** It only decides how skilled they are in which spot.
- If there is no main position at all, the game may behave awkwardly, so keep at least one as Natural.
- The exact names and abbreviations of outfield positions are shown according to the UI language. The picture above is the English UI.
