# Club Board Tab: Manager Rating · Board Requests

> **Where**: **Club** › select a club › **Board** tab  
> **Supported versions**: FMM27 (**national teams do not have this tab**)

## 1. Screen
![Board tab](../../images/04_clubs/pc_club_board.png)

Two cards.

### MANAGER RATING — all clubs
| Item | Input | Description |
|---|---|---|
| **Board rating (−20 to 20)** | `[− 0 +]` | The value with which the board rates the manager. **−20 to 20**. Stored in one slot of the finance record |

- It exists for AI clubs as well as your own club. There is no explanatory note.
- A higher value is used to mean higher confidence in the manager, but in-game effects such as dismissal criteria have not been checked.

### BOARD REQUESTS (n) — my club only
![Edit board requests](../../images/04_clubs/pc_club_board_edit.png)

One row is one request (picture: `Expand stadium`, `Improve training facilities`).
| Column | Description |
|---|---|
| **Request** | Request type (dropdown, **7 types excluding resignation**) |
| **Status** | Status (picture: `Pending` = under review) |
| **Requested** | Request date (calendar) |
| **Due date** | Deadline (calendar) |
| **✕** | Remove the request |

- **Add request**: choose a request type and add it. A new row is created with **today's date · Pending**.
- **Undo**: reverts unsaved changes.
- If there are no requests: `No request records.`

## 2. Usage examples
| What you want | How |
|---|---|
| **Raise the manager rating** to lower dismissal risk | Set Board rating to +10 or higher |
| Make a facilities request look **accepted by the board** | Add a request row and change its status |
| Clean up piled-up requests | Remove with ✕ on the row |
| Many clubs' ratings at once | [Club bulk edit](01_search_filter_bulk.md) `Board's manager rating` |

## 3. Verification level
Verified on PC. The in-game result of each request type, and whether resignation requests are supported, have not been checked.
