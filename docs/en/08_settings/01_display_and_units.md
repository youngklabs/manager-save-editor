# Settings: Language · Navigation · Date · Theme · Currency · Wage · Attribute Display

> **Where**: Left menu **Settings** (before a save is open, **Settings** at the bottom left of the start screen)  
> **Supported**: FMM26 / FMM27

## 1. The screen at a glance
![Settings screen](../../images/08_settings/pc_settings.png)

The **SETTINGS** card on the left holds display settings; the **HOW TO USE** card on the right has the usage steps, graphics-link notes, regen-prediction notes and a link to the website. Scroll down for **ADD-ONS** (real names · koreanize) and **ABOUT**.

**Every setting applies the moment you choose it and is stored in the app.** The save file (`.fms`) does not change; only **how things are displayed** does.

## 2. Item by item

### 2-1. Language
`System default` · the supported languages (as many as there are language packs). Choosing one changes the whole UI at once.
- `System default` follows the device language; if it is unsupported, English is shown.
- **Koreanize** appears in Settings only when the app language is `한국어` ([Koreanize](../09_extras/02_koreanize.md)).

### 2-2. Navigation
Chooses how items open when you tap a player, club or competition in a list.
| Option | Behavior |
|---|---|
| **Open in a new tab** (default) | Opens as a **new tab** in the tab strip. Good for comparing several players |
| **Stay in the current tab** | Changes the screen within the current tab (use `← →` for history). Tabs do not pile up |

### 2-3. Keep screen on
| Option | Behavior |
|---|---|
| **On (while using the app)** (default) | The screen does not turn off while you use the app; prevents it going dark during big saves or applies |
| **Off (follow device settings)** | Follows the device's screen timeout |

### 2-4. Date format
Only changes how dates are drawn; sorting, comparing and stored values are unaffected.
| Format | Example |
|---|---|
| Year.Month.Day (default) | 2027.09.11 |
| Year-Month-Day | 2027-09-11 |
| Year/Month/Day | 2027/09/11 |
| Day-Month-Year | 11-09-2027 |
| Day/Month/Year | 11/09/2027 |
| Day.Month.Year | 11.09.2027 |
| Month/Day/Year | 09/11/2027 |
| Long format | Korean `2027년 9월 11일` · English `11 Sep 2027` |

### 2-5. Theme
`Light` · `Dark` · `Follow system`. Colors change immediately.

### 2-6. Currency · Wage period
Decides in which currency and period money (wages, transfer fees, budgets, prizes …) is **shown and entered**.
| Currency | Symbol | Rate (per £1) |
|---|---|---|
| British pound | £ | 1 |
| Euro | € | 1.17 |
| US dollar | $ | 1.27 |
| Korean won | ₩ | 1,875.9 |
| Japanese yen | ¥ | 190 |
| Chinese yuan | ¥ | 9.2 |

- The rates are **fixed in the app**, not live exchange rates. The save keeps the original unit; only display and input are converted.
- **Wage period**: `Weekly` (default, the game's weekly wage) · `Monthly` (weekly × 52/12) · `Yearly` (weekly × 52). Labels in contract and wage cards (for example `KOREAN WON · WEEKLY WAGE`) follow this setting.
- The step of the `[− +]` buttons also depends on the currency (for won, units of 100 million, etc.).
- Note below: "Amounts are shown in the chosen currency and wage period."

### 2-7. Intrinsic attribute display
| Option | Meaning |
|---|---|
| **1~20** (default) | **Internal values** such as personality (adaptability, ambition) are converted to the game's `1~20` scale for display and input |
| **Stored value (−128–127)** | Shows and takes the **raw integer** stored in the save |

Ordinary technical, physical and mental attributes appear on the game-style `1~20` scale regardless of this setting. Use this setting when you want to see **internal-value items** whose conversion to the game is not fully confirmed as raw values.

## 3. Examples
| Goal | Setting |
|---|---|
| Enter wages in Korean won | Currency `Korean won` + Wage period `Weekly`/`Yearly` |
| Compare by yearly salary | Wage period `Yearly` |
| Too many tabs | Navigation `Stay in the current tab` |
| Use in bright light | Theme `Light` |
| Korean UI is inconvenient | Language `English` |

## 4. Notes
- Settings are stored on the device (the app) and **not per save.**
- When you change currency or wage basis and type a value, the app **converts it back to the original unit** to save. Rounding can differ by a tiny amount, so check in `£` when exact amounts matter.

## 5. Verification level
Checked against the PC screen and the options in code. It works on the phone too, but each option was not compared one by one on the phone.
