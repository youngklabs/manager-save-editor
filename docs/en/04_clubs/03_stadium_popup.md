# Stadium Popup

> **Where**: **Club** › select a club › **Info** tab › the ↗ icon at the right of the **HOME STADIUM** row  
> **Supported versions**: FMM26 / FMM27

## 1. How to open it
There is no separate stadium menu. Tap the ↗ (`open in new`) icon at the end of the home stadium row in the club Info tab and the popup appears. For clubs with no stadium (reserve teams etc.) the icon is gray and does not open.

![Stadium popup](../../images/04_clubs/pc_stadium_popup.png)

## 2. Layout
Header: stadium name · flag · `Nation · Stadium #number`. **Close** at the top right.

### STADIUM INFO
| Item | Editable | Description |
|---|---|---|
| **Name** | Edit | Stadium name (up to 300 bytes) |
| **Capacity** | Edit `[− 60,450 +]` | Seating capacity |
| **Expansion capacity** | Edit | Capacity after expansion (picture: 61,900) |
| **City ID** | Edit | City number (picture: 824) |
| **City info** | Read-only | Reads the city table and shows `Nation · City`. For numbers whose city name is unknown, a home-city style label such as `Nation · Home city` |
| **Stadium ID** | Read-only | Stadium number |
| **UID** | Read-only | Game-wide unique value |

### HOME CLUBS (n)
The list of clubs using this stadium (picture: 1 club, Manchester City). Tapping a row closes the popup and moves to **that club's Info tab**. If no club uses it, `No home club` is shown.

## 3. Know this — a stadium is a "shared resource"
- Changing capacity, name, or city changes **the stadium's own values**. It applies to every other club that uses the same stadium (first team and reserves, local rivals, etc.). If the HOME CLUBS list has two or more, check the range of impact first.
- **Assigning a different stadium** to a club is done not in the popup but with the **Stadium** selector in the Info tab or the `Home stadium` item in [club bulk edit](01_search_filter_bulk.md).
- The city has no name-based picker; you **enter it by number**.

## 4. Usage examples
| What you want | How |
|---|---|
| Make it look like a **newly built stadium** by enlarging capacity | Raise Capacity and Expansion capacity together (the expansion value at least the current value) |
| Localize the stadium name | Enter Name |
| Check a stadium shared by two clubs | The HOME CLUBS list |
| Avoid unrealistic values | A normal range (10,000–120,000) is recommended. In-game behavior at extreme values has not been checked |

## 5. Verification level
Viewing and editing are verified on PC (re-parse comparison). It has not been loaded in the game.
