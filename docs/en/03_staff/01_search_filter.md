# Staff List · Search · Filters · Column Settings

> **Where**: Left menu **Staff**  
> **Supported**: FMM26 / FMM27

## 1. What you can do here
Find the **managers, coaches, scouts, medical staff, player-staff and referees** in the save in **one list.** Referees are in the same list, with the role `Referee`.

![Staff list](../../images/03_staff/pc_list_staff.png)

- Left: the **Search staff** box + **FILTERS** (Add filter / Add condition / Remove condition).
- Right: a `Result 9,225 staff` table. Click a column title to sort; top right has **Bulk edit** and ⚙ (column settings).
- Click a row to open the [staff detail](04_profile_and_roles.md).

## 2. Meaning of the default columns
| Column (English UI) | Value | Note |
|---|---|---|
| **Name** | Name | |
| **Role** | Manager · Coach · Scout · Medical staff · Referee etc. | One person can have several roles, shown like `Manager · Coach` |
| **Age** | Age | |
| **Nationality** | Nationality | |
| **Club** | **Club he/she belongs to** | Only the club whose job slot the person sits in. With no slot it is `Free agent`; a club in the contract table does not show here |
| **Club job** | **Job at the club** | Manager / Assistant manager / Coach / Scout / Medical staff / player-coach · player-manager · player-assistant manager. Decided by slot position |
| Other columns | National team · national team job · badge · aptitude · CA (Manager) · PA (Manager) etc. | Turn them on in ⚙ column settings |

> The most common misunderstanding: **the contract club and the club he/she belongs to differ.** Club on this screen is based on "does the person actually sit in that club's manager slot or staff slot". The contract club is visible only on the detail's Contract tab. Example: a coach whose contract still stands with a Japanese club but who is in no club's job slot shows as `Free agent`.

## 3. Name search
Typing in **Search staff** at the top left filters instantly by partial match of first name, surname and common name. Korean names are searchable in Korean only in a koreanized save.

## 4. Adding filters
**Add filter** opens the item picker.

![Staff filter item picker](../../images/03_staff/pc_filter_ent_staff_picker.png)

- Category tabs at the top: **All · Personal · Attributes · Contract · Relations**. You can also find an item by name with the search box.
- Choosing an item creates a condition row; choose the comparison (at least / at most / equal / contains …) and the value. Delete with the **x** at the right of the row.
- Several conditions are **AND**; another box made with **Add condition** is **OR**. The rules are the same as the player filter, so see [filter AND/OR](../02_players/02_filter_and_or.md).

### 4-1. All filter items (43)
| Category | Item | Input | Description |
|---|---|---|---|
| Personal | Name | Text | Compare by display name / first name / surname / common name |
| | ID | Number | ID and UID are different values |
| | Date of birth · Age | Date · number | |
| | Nationality · Other nationalities | Nation | Other nationalities: any / all / none |
| | Gender | Choice | |
| | Spoken languages | Language | |
| | Also a player | Yes/No | People who also have a player record |
| | Role | Contains · Not contains · Exact | Player, manager, coach, scout, medical, referee. `Exact` = people with **only** the chosen roles |
| Attributes › Personality | 8 personality values | Number 1–20 | Common to all roles |
| Attributes › Manager | CA · PA · Reputation (3) · Formation | Number / 12 formations | People without a manager record have no value |
| Attributes › Coach | Specialism (7) · Badge (3) · Aptitude (4) · Trainable preferred moves | Choice / contains list | The last item is computed (decided by specialism, badge and record number) |
| Attributes › Scout | Specialism (4) · Badge (3) · Aptitude (4) | Choice | |
| Attributes › Medical | Specialism (2) · Badge (3) · Aptitude (4) | Choice | |
| Attributes › Referee | CA · PA · Reputation · 6 attributes · International referee · Grade · Competitions officiated | Number / Yes-No / list | **Separate** from manager CA and PA |
| Contract | Club job (9) · National team job (4) | Equals/Not | By slot position |
| | Club · National team | Contains/Not contains | Belonging (by slot) |
| | Contract start · expiry · Wage | Date / amount | |
| Relations | Liked/disliked clubs · people | Contains/Not contains | Same items as the player filter |

- People **without** that role record are not matched by that role's items (neither contains nor not-contains). Example: a `Specialism (Coach)` filter targets coaches only.
- Items the save could not read are disabled (grey).

### 4-2. Filter examples
| Goal | Conditions |
|---|---|
| **Find free-agent staff** (hiring candidates) | `Club job` equals `Free agent` |
| Only my club's coaching staff | `Club` contains `my club` + `Role` contains `Coach` |
| **Managers with CA 150 or more** | `Role` contains `Manager` + `CA (Manager)` at least `150` |
| Gold-badge goalkeeping coaches | `Badge (Coach)` equals `Gold` + `Specialism (Coach)` equals `Goalkeeper` |
| Staff whose contract ends soon | `Contract expiry` before `2027-01-01` |
| Coaches who can teach a given preferred move | `Trainable preferred moves` contains `the move you want` |
| Referees from Italy | `Role` contains `Referee` + `Nationality` equals `Italy` |

## 5. Column settings (⚙)
![Column settings](../../images/03_staff/pc_staff_columns_sheet.png)

- The column candidates are built automatically from the filter items above, with table-only columns such as badge and aptitude added.
- Checks are **temporary** and take effect only after **Apply.** The same item cannot be duplicated and the **Name** column is fixed.
- A cell for someone without that role shows `-`. Settings are saved.

## 6. Features that continue from the list
- [Staff bulk edit](02_bulk_edit.md): edit the whole current list at once.
- Seating a new staff member at a club is done in [Club › Transfer tab](../04_clubs/06_squad_and_staff.md).

## 7. Verification level
List, filters and column settings were verified on PC, and some screens (club/national-team logos, flags) were also checked on a phone. These are display features, not subject to game verification.
