# Koreanize Names: Common-name Method · First/Last-name Method (Korean UI only)

> **Where**: **Settings** › set the language to **한국어** › **Add-ons** below › **인명 한글화 (Koreanize names) › Open**  
> **Supported**: FMM26 / FMM27 · **shown only when the app language is Korean** (it disappears if you switch to English)

## 1. What it does
It converts the English names of players, staff and managers into Korean pronunciation so they show in Korean in the game. The old values (first name · last name · common name) are stored as a **per-save history** so you can **restore** them. Settings text: "Converts player, staff and manager names to Korean. Choose between creating/changing the common name in Korean or changing the first and last names in Korean."

## 2. Two methods
![Koreanize step 1 window](../../images/09_extras/02_koreanize_step1.png)

Press **[자세히] (details)** on each method to expand an example and pros/cons.
| | Create/change the common name in Korean | Change first and last names to Korean |
|---|---|---|
| What it does | Leaves the English **first/last names as they are** and fills the **Common name** field with the Korean name | Changes the first/last name fields **themselves** to Korean (for Korean-origin people and those who already had a common name, the common name is tidied too) |
| Example | Original `Kevin De Bruyne` → in game `케빈 더 브라위너` | Same |
| Pros | The original English name stays, so you can look it up in English in the game and editor | **Newly generated people** (regens etc.) are also created with Korean names |
| Cons | New people are created with English names | The original English name is erased |

## 3. Walkthrough
### Step 1. Window 1: choose the method
Pick one of the two methods. If the save has a koreanize history, the **[원복] (Restore)** button is enabled.

### Step 2. Window 2: options
Press **[다음] (Next)**.
| Method | Options |
|---|---|
| **Common-name method** | 3 **notation styles** · 2 **scopes** |
| **First/last-name method** | Full name fixed · 2 scopes |

**Notation styles (common-name method)**
| Name | Description | Example |
|---|---|---|
| Full name | Whole name in Korean | 알베르트 아발로스 마르토스 |
| Short | If the name has 10+ characters, the first name becomes an initial | A.아발로스 마르토스 |
| Strong short | Initial plus one-word surname, mostly within 10 characters | A.아발로스 |

**Scope**
| Name | Description |
|---|---|
| Only people not yet koreanized | Adds only newly created people |
| Redo all | Rebuilds already koreanized people from their original names |

### Step 3. Run and save
Running queues the changes or applies them directly (watch the window's progress). When done, save with the top **Save** ([Save](../00_getting_started/04_save_and_backup.md)) and import in the game.

### Step 4. Restore
**[원복]** under window 1 returns the three fields (first name · last name · common name) to **their values before koreanizing.**

## 4. Watch out for truncation
Game screens truncate long names. A full name can be cut like `케빈 더 브라.....`; then **Short** or the **first/last-name method** (which shows `더 브라위너` where only the surname fits) reads better.

## 5. Examples
| Goal | How |
|---|---|
| Keep the English name as well | Common-name method · full name |
| Korean names for regens too | First/last-name method (new people also get Korean names) |
| Names are too long | Common-name method · short / strong short |
| Cancel later | **원복** in window 1 |

## 6. Notes
- It is a **bulk patch** of tens of thousands of names. **Back up the original `.fms` before running.**
- The menu is hidden in the English UI. Switch to Korean temporarily to use it.
- Conversion follows a **dictionary and rules**, and not every name is exact (names missing from the dictionary are made by pronunciation rules and may contain errors).
- Verification level: method choice, options and restore were tried on PC and phone, and Korean names showing in the game was confirmed. Errors in rule-based conversion can remain.
