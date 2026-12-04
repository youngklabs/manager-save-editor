# Game-Style Growth (Engine Growth) and Max Growth

> **Where**: player detail › **Attributes** tab › the **ENGINE GROWTH** card, and the **Max growth** button in the header area  
> **Supported versions**: FMM26 / FMM27

## 1. What this feature can do
Instead of only raising the CA number, it raises **CA and attributes together** following **the rules the game engine uses when it actually grows a player** (position weights, physical growth coefficients, etc.). Use it to grow a prospect naturally, "as if the game had grown them", or to preview the player after growth.

> **Important assumption**: the growth result is **"the growth that happens in the game assuming all conditions such as age, training method, and potential were ideal."** It is not a guarantee that the player will actually grow that way in the real game; it is "this much if they grow ideally".

## 2. The ENGINE GROWTH card

![ENGINE GROWTH card](../../images/02_players/pc_ability_growth.png)

| Button | Effect |
|---|---|
| **CA +5** | Raise CA by 5 and distribute attributes by the rules |
| **CA +10** | CA +10 |
| **CA +20** | CA +20 |
| **Full potential** | Raise CA **up to PA** |

### Order of use
1. Press a button.
2. The editor first **calculates a plan**. If there is nothing to change (already at PA or no change), an info window such as "…: There is nothing to change" appears and it ends. If the calculation fails, an info window with the failure reason appears.
3. If there is something to change, an **"Apply CA +10 growth?"** confirm window appears. Press **Apply** and the CA and attribute changes go on the change list as **a single operation**.
4. If you do not like it, **undo it in the operation log** (cancel at once), or use the top **Reset** to undo all unsaved changes.
5. If you like the result, **Save**.

### Examples
| Situation | Result |
|---|---|
| **CA +20** for a 20-year-old prospect with CA 140 | CA 160, with attributes distributed according to position weights (key attributes rise more) |
| **Full potential** for a player with PA 175, CA 140 | CA rises to 175 |
| **Full potential** for a player who is already CA = PA | A notice that there is nothing to change |
| Raise only CA +20 and compare with **Max growth** | Both use the same growth model, so the direction agrees |

## 3. Max growth (header area preview)
Turn on the **Max growth** button in the header area to **preview only the result without saving**.

![Screen with Max growth on](../../images/02_players/pc_ability_maxgrow.png)

- The **CA box** changes to **Predicted CA 195 / Now 187**, and the **PA box** shows **PA (actual) 195**.
- An increase like **▲1** is attached beside the attribute numbers, and the total appears beside the button like **▲6 ▼0**.
- Below it a green note line: "Predicted result if the player develops ideally from their current age · Rating 94.0 → 96.3" — the **predicted rating change** if they grow ideally from the current age.
- Turn it off to return to the original values. **This preview does not change the save.** To actually reflect it, use the ENGINE GROWTH buttons.

## 4. Good to know and limits
- **The growth amount of physical attributes is approximate.** The game's internal physical growth speed is not fully reproduced, so it is calculated with correction coefficients fitted to measured values, which is why the card carries a note. The technical and mental side is implemented close to the game's rules.
- The growth buttons are **in the direction of raising CA** (no decrease function). To lower CA, edit the CA box directly or use bulk edit.
- The **Growth +5/+10/+20/Full potential** quick buttons in bulk edit apply the same rules as this card to **the whole list** ([Bulk edit](04_bulk_edit.md)). Note, though, that bulk edit saves immediately when applied.
- **Verification level**: game load and screen comparison matched for a small number of players (2), and there is no broad game verification. It is recommended to use it while checking the player's state in the game after growth.
