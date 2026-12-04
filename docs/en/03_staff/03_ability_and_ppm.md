# Staff Attributes Tab: Role Abilities · Personality · Coach Preferred Moves

> **Where**: **Staff** › select a staff member › **Attributes** tab (the first tab)  
> **Supported versions**: FMM26 / FMM27

## 1. Know this first — each role has its own card
A staff member has one or more **role records**: manager, coach, scout, or medical staff. The Attributes tab shows **the cards that match the roles the person holds**. The **PERSONALITY** card on the right is common to every staff member.

| Role | Left card | Editable items |
|---|---|---|
| Manager | MANAGER ABILITY RECORD | CA · PA · Formation |
| Coach | COACH ROLE | Specialism · Aptitude (read-only) · Badge |
| Scout | SCOUT ROLE | Specialism · Aptitude · Badge |
| Medical staff | MEDICAL STAFF ROLE | Specialism · Aptitude · Badge |
| Referee | Three referee ability cards | See [§6](#6-referee-attributes) |

A person who is both manager and coach gets a **`Manager` / `Coach` toggle** at the top of the card, so you can switch between the role records and edit each one.

## 2. Manager — MANAGER ABILITY RECORD
![Manager and coach: manager record](../../images/03_staff/pc_staff_coach_role.png)

| Item | Input | Description |
|---|---|---|
| **Current ability (CA)** | `[− 132 +]` | The manager's current ability. In the picture: 132 |
| **Potential ability (PA)** | `[− 145 +]` | Potential ability |
| **Formation** | Dropdown | Preferred formation (12 options such as `4-2-3-1`, `3-4-3`). Affects the tactical frame AI managers prefer |

- This CA/PA is the **manager's coaching ability**. It shares a name with player CA but is a completely different value.
- Your own manager (the user) has a whitish header band, a `Manager (you) · National team Manager` chip, and shows only the manager card.

![Own manager's Attributes tab](../../images/03_staff/pc_staff_manager_role.png)

**Examples**
| What you want | How |
|---|---|
| Make your manager a **top manager** | CA 190 or higher, PA 200 (in the picture, MSE 27 is CA 140 / PA 200) |
| Make an AI manager play an **attacking 4-3-3** | Set Formation to `4-3-3` |

## 3. Coach — COACH ROLE
If the person has a coach role, press the `Coach` button to switch.

| Item | Input | Description |
|---|---|---|
| **Specialism** | Dropdown | 7 specialisms (e.g. Goalkeeper · Defending …). The training area the coach is in charge of |
| **Aptitude** | Read-only | Aptitude (`Natural`, etc.) **calculated automatically from PA**. You cannot change it directly |
| **Badge** | Dropdown | Bronze · Silver · Gold |

- A note at the bottom says: **Reputation is edited in the Personal tab.**

### Trainable preferred moves
Below the coach card, **chips for the preferred moves this coach can teach players** are shown read-only.

- **This is not a stored value; it is derived when the game starts.** Three inputs are used: the coach's record number (a random seed), **Specialism**, and **Badge**. The specialism decides the candidate list, the badge (Bronze 1 · Silver 2 · Gold 3) decides the **count**, and the record number decides **which ones are picked**.
- Tapping a chip changes nothing. Instead, **when you change Specialism or Badge, the chips are recalculated on the spot** (based on the unsaved edited values).
- If there is no result, `None` is shown. Chip names are the same as player preferred moves.
- People who are only scouts, medical staff, or managers do not have this card.
- **Verification level**: the formula was checked only against four PSG coaches on a phone screen (specialisms 2, 4, 6, 7, all Gold). For Bronze, Silver, and the other specialisms there is only the code calculation and no comparison against the game yet.

**Examples**
| What you want | How |
|---|---|
| Find a coach who can teach a certain preferred move | List filter `Trainable preferred moves` contains `the move you want` ([Staff filters](01_search_filter.md)) |
| **Increase the number of moves** a coach can teach with a Gold badge | Set Badge to `Gold` → chips are recalculated (Gold = 3) |

## 4. Scout / Medical staff
Role cards appear in the same place.

![Scout role](../../images/03_staff/pc_staff_scout_role.png)

| Card | Specialism choices | Aptitude | Badge |
|---|---|---|---|
| **SCOUT ROLE** | 4 options (picture: `Tactical analyst`; national-team scouts have e.g. `First-team scout`) | Selectable (picture: `Natural`) | Bronze / Silver / Gold |
| **MEDICAL STAFF ROLE** | 2 options (picture: `Rehabilitation`) | Selectable | Same |

![Medical staff role](../../images/03_staff/pc_staff_medical_role.png)

- For scouts and medical staff, **Aptitude can be chosen directly** (only coaches have it calculated automatically from PA).
- The concrete meaning of scout ability is only partly decoded (the game's internal tables), so it is not converted to numbers.

## 5. PERSONALITY — common to all staff
| Item | Range |
|---|---|
| Adaptability · Ambition · Determination · Loyalty · Pressure · Professionalism · Sportsmanship · Temperament | **1–20** each |

- The same eight traits apply to managers, coaches, scouts, medical staff, and referees. The list filter and bulk edit have the same items.
- Example: a manager with Loyalty 19 tends not to leave the club (Juanjo Valencia in the picture above). Raising Ambition and Determination affects the desire for a bigger club (the size of the effect has not been checked in the game).

## 6. Referee Attributes
Referees get three cards inside the same tab frame. For details see [Referees](06_referees.md).

## 7. Verification level
| Feature | Status |
|---|---|
| Manager CA · PA · Formation, personality editing | Verified on PC |
| Coach Specialism · Badge, scout and medical staff editing | Verified on PC |
| Coach preferred-move chips | Verified on PC; compared with 4 coaches on a phone screen (Gold only) |
