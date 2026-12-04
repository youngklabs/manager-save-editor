# Club Relations Tab: Affiliate (Sister) Clubs · Rival Clubs

> **Where**: **Club** › select a club › **Relations** tab  
> **Supported versions**: FMM26 / FMM27 (national teams have the same tab)

## 1. Screen
![Club Relations tab](../../images/04_clubs/pc_club_rel.png)

Two cards: **AFFILIATES (n)** (sister · partner clubs) on the left and **RIVALS (n/10)** (rival clubs) on the right.

## 2. AFFILIATES — sister (partner) clubs (up to 40)
One row is one affiliation.

| Element | Description |
|---|---|
| Club logo · name | The other club. Tap to open that club |
| **This club is** `Upper` / `Lower` | The **upper/lower relationship** of the two clubs. The side lit in green is the current value |
| **Time** start date ~ end date, **Indefinite** | Affiliation period. Turning on **Indefinite** disables the end date |
| **×** | Remove the affiliation |

> Mind the direction: the screen text says "This club is …", but according to the development docs this value means **whether the other club named in the row is above or below this club**. If the direction is confusing, before saving check how the opposite side looks in the other club's Relations tab.

### Adding an affiliation
Press `+ Add affiliate` and in the popup choose **Add upper club** / **Add lower club**.
- Add upper club: only clubs with **equal or higher reputation** appear in the list.
- Add lower club: only clubs with **equal or lower reputation** appear.
- **Clubs excluded** from the list: clubs already affiliated, national teams, the club itself, **clubs of a different gender**, and **lower teams (reserve · youth)**. In the real FM27 841 affiliation pairs there were no cases mixing genders or including lower teams, and the game clears lower-team affiliations on load.
- Once 40 are filled, no more can be added.

## 3. RIVALS — rival clubs (up to 10)
Add or remove (×) one club per row. With `+ Add rival club`, search and choose a club. You cannot choose the club itself, and adding is blocked once 10 are filled. A rival changes **only one club's list** (no rival is automatically created on the other club).

## 4. Usage examples
| What you want | How |
|---|---|
| Set a **derby rival** | In RIVALS add a club from the same city (add it separately on the other side too) |
| Remove an old rival | × on the row → Save |
| Create a **B-team partner club** | In AFFILIATES, `Add lower club` for a lower-reputation club |
| Assign the same rival to many clubs at once | The rival clubs item in [club bulk edit](01_search_filter_bulk.md) |
| Clear sister clubs in bulk | Bulk edit sister clubs `Clear all` (the other clubs are cleaned up too) |

## 5. Verification level
Verified on PC.
