# Referees

> **Where**: **Staff** list, select a row with `Role = Referee` (filter `Role` contains `Referee`, or search by name)  
> **Supported versions**: FMM27

## 1. Referees are in the staff list too
Referees are not a separate menu but **one role in the staff list**. Name, age, and nationality are shown, and Club and Club job are always `Free agent`. The detail opens in the same frame as regular staff (header + `Attributes | Personal | Contract | Relations` tabs).

![Referee Attributes tab](../../images/03_staff/pc_staff_referee_role.png)

The header has a neutral-color band, a `[Referee]` chip, and **CA · PA boxes** (e.g. Daniel Richardson, CA 80 / PA 80).

## 2. Cards in the Attributes tab
| Card | Items | Input |
|---|---|---|
| **ABILITY (CA · PA · REPUTATION)** | Current ability (CA) · Potential ability (PA) · Reputation (0–10,000) | `[− 80 +]`; reputation 0–10,000 |
| **ATTRIBUTES (1–20)** | Allowing Flow · Discipline · Important Matches · Pressure · Refereeing · Running The Line | 1–20 each |
| **PERSONALITY** | 8 personality traits | 1–20 each (same items as managers and coaches) |
| **INTERNATIONAL · GRADE** | International referee flag (estimated) · Grade (estimated) | Yes/No · 6 codes |
| **COMPETITIONS OFFICIATED** | Assigned competitions | **Read-only** list (picture: Novira Cup South) |

- A referee's **CA, PA, and reputation are separate from a manager's CA, PA, and reputation**. A referee's reputation range is also 0–10,000.
- The names of the six attributes are translations based on in-game wording and some are estimates. The exact meaning of the international flag and the grade is not confirmed, so the table marks them `(estimated)`.
- A referee's **assigned competitions** can be viewed but not changed.

## 3. Other tabs
| Tab | Content |
|---|---|
| **Personal** | Edit name, date of birth, nationality. No reputation card (reputation is in the Attributes card above) |
| **Contract** | No contract: `Free agent`, dates `-`, "Referees have no contract." |
| **Relations** | The same 4 cards as players. Referees can also have favourite/disliked clubs and people |

In the [role card](04_profile_and_roles.md) a referee shows only a single `Referee` line, and you cannot change to another role or add one.

## 4. Examples
| What you want | How |
|---|---|
| Make a **strict referee** | Raise Discipline and lower Allowing Flow (AI officiating tendency; the effect has not been checked in the game) |
| Let a low-reputation referee take **big matches** | Raise Important Matches and Pressure |
| Edit all referees at once | Filter `Role` contains `Referee` → [bulk edit](02_bulk_edit.md) (CA, PA, reputation, the 6 attributes, international flag and grade are supported) |
| See only referees from one country | Filter `Role` contains `Referee` + `Nationality` is `the country you want` |

## 5. Internal structure (reference)
Referee records live in a **separate table** from player and regular staff records, so they never overwrite each other. A referee number is a different value from player and staff numbers, and the names in the referee list contain some estimated links.

## 6. Verification level
Viewing and editing are verified on PC (edit referee CA, international flag, and personality → save → reopen and compare). How officiating tendencies change in the game has not been checked.
