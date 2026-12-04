# Nation Rules Tab: National Rules (Same Data as Competition Rules)

> **Where**: **Nation** › select a nation › **Rules** tab (shown only for nations with national rules)  
> **Supported**: FMM26 / FMM27

## 1. Concept
Several competitions of a nation (league, cups, lower leagues) **share part of the discipline, transfer-window, foreign-player and permit rules at nation level.** The nation **Rules** tab is where you see those shared rules, and it is **the same data** as the "National rules shared across all Men competitions in …" part of a competition's **Rules** tab. Editing on either side shows identically on both.

![Nation Rules: Discipline](../../images/06_nations/pc_nation_rules_disc.png)

- When both men's and women's rules exist, a **Men's rules / Women's rules** switch is at the top.
- Next to it are the sub-tabs: **Discipline · Transfer & reg. windows · Foreign & squad · Permit, contract & FFP** (a competition's Match & format is not national, so it is absent).
- A nation without national rules does not show the Rules tab; when it cannot be opened it says the nation has no editable national-rule data.

## 2. Sub-tab summary (item details are in the competition rules pages)
| Sub-tab | Main content | Details |
|---|---|---|
| **Discipline** | Accumulated-yellow ban thresholds and direct-red suspension length per competition class | [Competition rules ①](../07_competitions/04_rules_match_discipline_transfer.md) |
| **Transfer & reg. windows** | Start/end month and day of summer and winter windows · squad registration periods | [Competition rules ①](../07_competitions/04_rules_match_discipline_transfer.md) |
| **Foreign & squad** | Minimum homegrown · maximum squad · loan limits | [Competition rules ②](../07_competitions/05_rules_foreign_loan_visa.md) |
| **Permit, contract & FFP** | Work permit · pre-contract period · financial rules (FFP) | [Competition rules ②](../07_competitions/05_rules_foreign_loan_visa.md) |

![Nation Rules: Permit, contract & FFP](../../images/06_nations/pc_nation_rules_fin.png)

## 3. How to use — typical cases
| Goal | How |
|---|---|
| **Change the 5-yellow-card ban to 3 in all English competitions** | Discipline › set `Yellow card ban at 5 cards` of that competition class to `3`. It applies to every competition using the same rule |
| Open the transfer market earlier | Transfer & reg. windows › Start month/day of the Summer Transfer windows |
| Relax the foreign quota | Foreign & squad › the related limit |
| Make permit review easier | Permit, contract & FFP › Assessment type / Review period |

> **Scope warning**: national rules apply to **several competitions of that nation at once.** If you want to change only one competition, first check in the competition screen whether it is a "competition that uses the shared rules" from its note.

## 4. Verification level
Verified on PC (re-parsing confirmed that the same value is read whichever of competition or nation you edit). **The in-game effect has not been verified yet.** Rules and prizes mix interpreted and not-yet-interpreted items, so also see the verification level in the [competition rules pages](../07_competitions/04_rules_match_discipline_transfer.md).
