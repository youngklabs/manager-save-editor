# Nations: List · Search · Basic Info · FIFA Ranking · Players · Clubs · Competitions

> **Where**: Left menu **Nation**  
> **Supported**: FMM26 / FMM27

## 1. The nation list
![Nation list](../../images/06_nations/pc_list_nations.png)

- Left: **Search nations** (name, code) and **FILTERS**. Right: a `Result 251 nations` table. Click a column title to sort (the picture is Players descending).
- Default columns: **Nation · Players** (players of that nationality) · **Clubs** (number of clubs) · **FIFA Ranking** (picture: `Position 1`) · **National team Avg CA / Avg PA / Avg rating** (national-team averages).
- Change the displayed items with ⚙ **column settings**. **Nations have no bulk edit.**
- Click a row to open the nation detail.

### Filters
![Nation filter items](../../images/06_nations/pc_filter_ent_nations_picker.png)

Pick items from the category tabs (nation name · confederation · FIFA ranking · players/clubs count · national-team average ability and so on). Combination rules are the same as [filter AND/OR](../02_players/02_filter_and_or.md).

| Goal | How |
|---|---|
| **The nation with the most players** | Sort by the `Players` column title |
| Nations ranked in the FIFA top 10 | FIFA ranking filter at most `10` |
| Nations with a high national-team average CA | Turn on `National team Avg CA` in column settings and sort |

## 2. Nation detail — header and tabs
Header: big flag · `Nation name (code)` · `Short: abbreviation · Nation #number · UID`.
Tabs: **Basic info · Players (n) · National teams (4) · Clubs (n) · Competitions (n)** (plus **Rules** only for nations with national rules → [next page](02_nation_rules_sync.md)).

## 3. Basic info tab
![Nation basic info](../../images/06_nations/pc_nation_info.png)

### BASIC INFO
| Item | Description |
|---|---|
| **Name / Short name** | Nation name / abbreviation |
| **Code / UID / ID** | 3-letter code (`ALG`), UID, nation number |
| **Confederation** | Confederation (`Africa (CAF)`) |
| **Capital** | Capital city |
| **Spoken languages** | Languages and shares (picture: Arabic 98%, French 50%, Berber 20%) |
| EU · region marks | Only for the relevant nations |

All **read-only.**

### FIFA RANKING
| Item | Editing | Description |
|---|---|---|
| **FIFA Ranking (Men) / (Women)** | Read | Position (`Rank 29`; `Auto` means it is calculated automatically) |
| **Ranking points (Men) / (Women)** | **Edit** `[− 1,576 +]` | Ranking points |

Note: "Editing points recalculates the ranking; nations pushed down change too." — **when you edit points the ranking is recalculated automatically, and other nations that get pushed down change as well.**

**Examples**
| Goal | How |
|---|---|
| **Make Korea FIFA No. 1** | Enter a Ranking points (Men) for Korea higher than the current No. 1 → ranks are recalculated and the old nations move down one place each |
| Adjust the women's ranking | Ranking points (Women), same way |

## 4. Players tab
![Nation players tab](../../images/06_nations/pc_nation_players.png)

All **players of that nationality** (picture: 189). Columns: Name · Position · Age · Nationality · Club · CA · PA · Rating · Growth rating. Sort by column title; clicking a name goes to the player detail. The colored box in the rating cell uses the same color scale as the [Rating tab](../02_players/15_relations_rating_regen.md).

## 5. National teams tab
![National teams tab](../../images/06_nations/pc_nation_nt.png)

Four national teams are listed: **Senior men · U21 men · Senior women · U21 women**. Each row shows `n players · rep (reputation) · senior/U21`. A team with 0 players is an empty national team. Clicking a row goes to the [national-team club detail](../04_clubs/11_kits_and_nt_squad.md) (squad swap and staff assignment are there).

## 6. Clubs tab
![Nation clubs tab](../../images/06_nations/pc_nation_clubs.png)

The nation's clubs table (Club · Type · League · Reputation · Players · Stadium). Clicking a club opens the club detail.

## 7. Competitions tab
![Nation competitions tab](../../images/06_nations/pc_nation_comps.png)

A table of competitions belonging to the nation (Competition · Kind · Clubs in this nation). With none, it says `No competitions`.

## 8. Verification level
Display and FIFA ranking point editing were verified on PC. The effect of the ranking on national-team selection or draws in the game has not been checked.
