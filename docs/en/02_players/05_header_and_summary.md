# How to Read the Player Detail Header Area (the Fixed Screen)

> **Where**: **Players** › click a player row → the very top of the screen  
> **Supported versions**: FMM26 / FMM27 (the our-team transfer outlook chip is a calculated value; be sure to read the accuracy note below)

## 1. What this area is
The player detail has 8 tabs (Attributes · Personal · Contract · Career · Positions & Preferred Moves · Status · Relations · Rating). This **header area stays fixed at the top as you move between tabs**. Whatever you edit in whichever tab, you can see right at the top how the player's current appearance (CA/PA, attribute summary, positions) changed.

> **It is read-only.** You do not enter values directly in the header area. Values are edited in each tab (mostly **Attributes**), and the result is recalculated and shown here automatically.

![Player detail header area](../../images/02_players/03_player_ability.png)

## 2. Scanning from top to bottom

### 2-1. Title band (top row)
| Element | Description |
|---|---|
| **Face photo** | The real face appears only when graphics linking (FMF) is set up. Before linking, a default picture. For linking see the [Getting started](../00_getting_started/) guide. |
| **Name** | If the name has Koreanization (common name) applied, it shows in Korean. |
| **Club logo + (club name)** | Attached small beside the name. **Tapping it goes to that club's screen.** For national team membership, a flag and `(XX national team)` appear instead of the logo. |
| **Also-staff chip** | Attached beside the name only for a person who is a player and also has a staff record (player-coach etc.). In that case a **[Player \| Staff]** toggle button appears to the left of the CA box, so you can move to the same person's staff screen. |
| **(Regen original) box** | For a regen (regenerated) player, a blue box in the name row shows the original player. Normal players do not have it. |
| **CA / PA boxes** | The two big numbers at the far right. **CA** = current ability, **PA** = potential ability (1–200). The same values as `ABILITY (1-200)` in the Attributes tab. |

### 2-2. Info line
A single line like `1993.07.28 (33 yrs)` · `England + Ireland` · `Striker`: **date of birth (age) · nationality (joined with `+` for dual nationality, with flags) · main position**.

### 2-3. View toggle buttons (right)
| Button | Action |
|---|---|
| **Outfield / Goalkeeper** | Switches the three attribute columns below between outfield and goalkeeper names. **A goalkeeper opens in Goalkeeper view from the start.** Only the view changes; stored values do not. |
| **Max growth** | When on, previews "how this player looks at maximum growth" (§4 below). Off returns to normal. |

### 2-4. Attribute summary, 3 columns (Technical / Mental / Physical)
A summary of the **displayed attributes (1–20)** seen on the game screen. Values stored in the save are converted by the game's formula, so when you edit a value in the Attributes tab, this is **recalculated immediately** too.

- Number colors: **high = green · medium = yellow · low = red** show strength at a glance. (In the picture above Shooting 20 is green and Tackling 8 is yellow-brown.)
- Items in outfield view
  - Technical: Aerial · Crossing · Dribbling · Passing · Shooting · Tackling · Technique
  - Mental: Aggression · Creativity · Decisions · Leadership · Movement · Positioning · Teamwork
  - Physical: Pace · Stamina · Strength
- In **Goalkeeper view** the first column title changes to **Goalkeeping** with Aerial · Agility · Communication · Handling · Kicking · Reflexes · Technique. The mental column becomes Aggression · Vision · Decisions · Leadership · Throwing · Positioning · Teamwork, and the physical column stays the same.
- The **number of attributes raised or lowered by editing** is attached as `▲n ▼n`. It appears only after editing, and is for judging how big your change is.

### 2-5. Position pitch (right)
- On a small football pitch picture, **the positions this player can play are shown as circles** (GK, DMC, MC, AMC, AML, AMR, ST, etc.). If several positions are possible, several circles light up.
- The circle color depends on the **proficiency** at that position. The main position looks greenish, and the less familiar a position is, the more it goes toward yellow, orange, and red. Exact proficiency numbers and editing are in the **Positions & Preferred Moves** tab ([Positions · preferred moves](09_position_and_ppm.md)).
- Under the pitch, **Left foot / Right foot** numbers (1–20, left and right foot ability) are attached. In the picture above, Left foot 16, Right foot 20.

### 2-6. Our team transfer outlook
A small chip attached with a divider line **under the Physical column**. It shows at a glance "if our team (the club I manage) tries to sign this player, will the player agree?". It has three lines.

1. Title `Our team transfer outlook` (small gray text)
2. `● verdict` — a colored dot and one word
3. A one-line description — up to two lines if long, cut with … if it overflows.

| Verdict | Color | Meaning |
|---|---|---|
| ● **Likely to accept** | Green | Judged to be interested |
| ● **Difficult** | Orange | Money and appeal conditions do not fit, so persuasion is hard |
| ● **Will refuse** | Red | Caught by transfer restriction rules (nationality · league combination etc.), or the gap in club reputation, value, budget, or standing is too large |
| ● **Cannot calculate** | Gray | The information needed for the calculation is missing (no club managed · managing only a national team · already our player · contract/club information unreadable, etc.). The one-line description **tells you the reason.** |

**Structure of the one-line description**: a `main phrase` followed by one ` · supporting phrase` (the supporting phrase may be absent).

- For Likely to accept, a helpful circumstance (plenty of playing time at our team / a move to a bigger club / contract expiry near) is attached first, and if there is none, one caution (an ongoing loan or agreement / heavy competition for a place at our team / lower level than the competition the player played in / fee burden / the player's club has higher standing) is attached.
- For Difficult and Will refuse, one more **blocking reason** that the main phrase has not already stated is attached.
- When refused because of transfer restrictions or special club conditions, only the main phrase appears with no supporting phrase.

> **An honest note on accuracy**: this chip is **a reference estimate the editor calculates, not a value stored in the save.** The game's verdict branches were analyzed and ported, but some inputs such as the transferable amount, club appeal, and player value are obtained from the save as **approximations**. **It has not been verified 1:1 against actual acceptance or refusal when an offer is really made in the game.** Use it only as "roughly this mood", and for a precise negotiation judgment read it together with the values in [Offer negotiation outlook](../05_offers/04_negotiation_outlook.md). It calculates just one player, so it does not slow things down.

## 3. Usage examples
| Situation | How to use it |
|---|---|
| You want to see **how much things changed** after editing attributes | Change a value in the Attributes tab and check the numbers and colors in the 3 columns above and `▲n ▼n` |
| You want to see a goalkeeper's reflexes etc. as **in-game displayed values** | Switch to Goalkeeper view with the Outfield/Goalkeeper toggle |
| You wonder how good this prospect **will become** | Turn on **Max growth** and check the predicted CA and attribute changes |
| You want to know at a glance **which positions** the player can play | Check the circles on the right pitch, and to change them go to the Positions & Preferred Moves tab |
| You want a rough idea whether a signing target **will respond to our team's offer** | Check the verdict and one-line description of the chip under the Physical column. Read the blocking reason, then change the offering club or terms and recheck in [Offers](../05_offers/01_offers_list_and_filter.md) |
| You want to go to this player's **current club screen** | Tap the club logo/name beside the name |

## 4. Max growth (maximum growth preview)
- When on, the CA box becomes **"Predicted CA / PA"** and an **▲ change** appears beside the attribute numbers. It is an **expected value calculated** by the growth model (based on age, PA, position) and is not saved.
- To actually reflect values in that direction, use the growth function in the **ENGINE GROWTH** area of the Attributes tab. For details see [Growth function](07_engine_growth.md).
- This prediction is also **for reference only**, with no guarantee that it matches the result when the game actually grows the player.

## 5. Good to know
- The attributes in the header area are **game displayed values (1–20)**, and some boxes in the Attributes tab are stored save values as they are (e.g. CA/PA in the 1–200 range). Even the same ability can be on a different scale, so do not compare numbers directly.
- Some displayed attributes are items **whose in-game displayed value changes with CA** (marked `*` in the Attributes tab). If you change CA, the summary number of these items moves too.
- If you change the attribute display mode (internal value / 1–20) in Settings, the notation of the relevant boxes follows.
- In the detail screen, **Reset** undoes all changes you have not saved yet, and **Save** writes to the save. The header numbers go back along with it.
