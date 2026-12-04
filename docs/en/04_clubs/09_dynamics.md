# Club Dynamics Tab: Mentoring · Social Groups · Hierarchy · Relationships (Links)

> **Where**: **Club** › select a club › **Dynamics** tab  
> **Supported versions**: FMM27 (**my club only**. Other clubs show a notice)

Four sub-tabs: **Mentoring / Social groups / Hierarchy / Relations**. Player morale and team mood are neither shown nor edited in this tab (edit them in the player Status tab).

> If the save has no dynamics area for my club (e.g. right after changing clubs), Social groups · Hierarchy · Relations show only "No in-game dynamics have been created yet.", and only Mentoring can be used as-is with the squad list. Also, the game **recalculates** these values when the screen is entered, so whether edits persist must be checked in the game.

## 1. Social groups
![Social groups](../../images/04_clubs/pc_club_dynamics_group.png)

Four boxes hold player buttons: **CORE GROUP · SECONDARY GROUP · OTHER · NONE**.
- Tap a player button to choose where to move them. Turn on **Select several** to check several players and move them at once with `Move n here`.

## 2. Hierarchy
![Hierarchy](../../images/04_clubs/pc_club_dynamics_rank.png)

Three rows: **TEAM LEADERS · INFLUENTIAL PLAYERS · OTHER**. Operation is the same as social groups.

## 3. Relations (links)
![Links](../../images/04_clubs/pc_club_dynamics_link.png)

- Left **PLAYER**: the player list (most links first, showing good/bad counts). All shows everyone.
- Right **LINKS (n)**: one link row = two players · bar · `[−] score [+]` · grade (`Very good · Good …`) · ✕ (remove). Score **−100 to 100**.
- **Add link**, **Make shown links good or better** (sets every shown link to `Good` or higher), **Undo**.

## 4. Mentoring
![Mentoring](../../images/04_clubs/pc_club_dynamics_mentor.png)

- **MENTORING PARTNERSHIPS (n)**: mentor · mentee (**age 23 or under**) · progress (0–100) · duration (weeks). If none, `No mentoring partnerships.` and **Add mentoring**.
- If you change the mentor or mentee, **progress restarts from 0**. You can edit or delete the progress and weeks of existing pairs, and there is Undo.
- A newly created pair record has exactly the same byte structure as a record the game creates (compared on PC).

## 5. Usage examples
| What you want | How |
|---|---|
| **Move a first-team player into the core group** | Social groups: select the player → move to Core group |
| Improve links between players in conflict | Relations › link score `+`, or `Make shown links good or better` |
| **A veteran mentor for a prospect** | Mentoring › Add mentoring › choose mentor and mentee |
| Designate a team leader | Hierarchy › move to Team leaders |

## 6. Verification level
Verified on PC (the structure is REA-based). Whether the game keeps the edits as they are has not been checked.
