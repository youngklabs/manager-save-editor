# Staff Personal Tab: Personal Info · Reputation · Add/Change Roles · Player-Staff

> **Where**: **Staff** › select a staff member › **Personal** tab  
> **Supported versions**: FMM27 (the role card's change buttons are active only on saves that pass the internal checks)

## 1. Layout
This shows **the same screen** as the player Personal tab, in staff mode (see the [player Profile doc](../02_players/08_profile_and_face.md)). Only the differences in staff mode are listed below.

![Staff Personal tab](../../images/03_staff/pc_staff_coach_profile.png)

| Card | Content |
|---|---|
| **PICTURE** | Photo. Before graphics are linked, a `Graphics are not linked…` notice with Add / Edit / Delete buttons |
| **NAME** | Name · Surname · Common name (tap 🔍 to search and change) · Display name · Person ID · UID |
| **BASIC INFO** | Date of birth (calendar) · Age (automatic) · Nationality · Ethnicity. **No height, weight, squad number, or preferred number** |
| **OTHER NATIONALITIES (n/3)** | Up to 3 extra nationalities |
| **NATIONAL TEAM (PLAYING DAYS)** | Caps · Goals · U21 caps · U21 goals from the playing career. No national-team membership or international retirement rows |
| **REPUTATION (0–10,000)** | Home / Current (/ World) Reputation. **Shown only for people with a managerial record** |
| **Role card** | See §3 below |

- **There are two kinds of ID.** Person ID (internal person number) and UID (game-wide person value) are different values and are never interchangeable.
- A **manager's Reputation** is edited in this tab (the Attributes tab also has a note at the bottom: "Reputation is edited in the Personal tab").

## 2. Player-staff
A person who is both a player and a staff member keeps **player edit data and staff edit data separate**, under two numbers. Editing one side never overwrites the other side's record.

- In the list, such people show Club job as `Player-Coach` / `Player-Manager` / `Player-Assistant manager`.
- The filter `Also a player` (Yes/No) finds only these people.

## 3. Role card — adding and converting roles
A small card below Basic info shows **the roles held, the club job**, and the change buttons.

| Current state | Buttons shown | Result |
|---|---|---|
| Manager only | **Add coach** / **Change to medical staff** | Manager + coach / convert to medical staff |
| Manager + coach | **Remove coach** / **Change to medical staff** | Remove coach (manager remains) / convert |
| Medical staff | **Change to manager** / **Change to manager + coach** | Convert |
| Scout | **Remove scout** (only when another role is also held) | If scout is the only role, it is the last role, so there is no remove button |
| All of the above | **Add scout** | **Adds** the scout role (possible alongside other roles) |

Rules and limits:
- **There is no button to remove the last remaining role.** The engine also refuses it.
- If the person **currently sits in a club job slot**, the convert and remove buttons are disabled and a notice is shown. Release the post first (club › Transfer tab).
- There is no function to turn a staff member **into a player** or **into a referee**.
- Saves that fail the internal pre-check show no buttons, only the notice "Scouts cannot be added or removed in this save."
- The current post (club job) is read-only. Change posts through staff moves in the [club › Transfer tab](../04_clubs/06_squad_and_staff.md).

**Examples**
| What you want | How |
|---|---|
| **Use a manager as a coach too** | Personal › role card **Add coach** |
| Turn an unused medical staff member into a **manager candidate** | **Change to manager** (only when they hold no post) |
| Give a coach a **scout's eye** | **Add scout** |

## 4. Verification level
| Feature | Status |
|---|---|
| Personal info and reputation editing | Verified on PC |
| Role conversion (add/remove coach, medical staff ↔ manager) | Verified on PC |
| Adding a scout | On a phone, the **edited save loaded in the game** and the staff profile role showed "Scout" (coach case). **Removal is not verified** |
