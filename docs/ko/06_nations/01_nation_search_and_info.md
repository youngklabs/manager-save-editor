# 국가: 목록 · 검색 · 기본 정보 · FIFA 랭킹 · 선수 · 구단 · 대회

> **접근 경로**: 좌측 메뉴 **Nation (국가)**  
> **지원 버전**: FMM26 / FMM27

## 1. 국가 목록
![국가 목록](../../images/06_nations/pc_list_nations.png)

- 왼쪽: **Search nations**(이름·코드), **FILTERS**. 오른쪽: `Result 251 nations` 표. 열 제목을 누르면 정렬(그림은 Players 내림차순).
- 기본 열: **Nation · Players**(국적 선수 수) · **Clubs**(구단 수) · **FIFA Ranking**(그림: `Position 1`) · **National team Avg CA / Avg PA / Avg rating**(대표팀 평균).
- ⚙ **열 설정**으로 표시 항목을 바꿉니다. **국가에는 다중수정이 없습니다.**
- 행을 누르면 국가 상세가 열립니다.

### 필터
![국가 필터 항목](../../images/06_nations/pc_filter_ent_nations_picker.png)

대분류 탭에서 항목을 고릅니다(국가 이름 · 대륙 연맹 · FIFA 랭킹 · 선수·구단 수 · 대표팀 평균 능력 등). 조합 규칙은 [필터 AND/OR](../02_players/02_filter_and_or.md)와 같습니다.

| 하고 싶은 일 | 방법 |
|---|---|
| **선수가 가장 많은 나라** | 열 제목 `Players` 정렬 |
| FIFA 랭킹 10위 이내 국가 | FIFA 랭킹 필터 이하 `10` |
| 대표팀 평균 CA가 높은 나라 | 열 설정에서 `National team Avg CA`를 켜고 정렬 |

## 2. 국가 상세 — 머리와 탭
머리: 큰 국기 · `국가 이름 (코드)` · `Short: 약칭 · Nation #번호 · UID`.
탭: **Basic info · Players (n) · National teams (4) · Clubs (n) · Competitions (n)** (+ 국가 규칙이 있는 나라만 **Rules**, → [다음 문서](02_nation_rules_sync.md)).

## 3. Basic info 탭
![국가 기본 정보](../../images/06_nations/pc_nation_info.png)

### BASIC INFO
| 항목 | 설명 |
|---|---|
| **Name / Short name** | 국가 이름 / 약칭 |
| **Code / UID / ID** | 3글자 코드(`ALG`), UID, 국가 번호 |
| **Confederation** | 대륙 연맹(`Africa (CAF)`) |
| **Capital** | 수도 |
| **Spoken languages** | 사용 언어와 비율(그림: 아랍어 98%, 프랑스어 50%, 베르베르어 20%) |
| EU · 권역 표시 | 해당 국가만 |

모두 **읽기 전용**입니다.

### FIFA RANKING
| 항목 | 편집 | 설명 |
|---|---|---|
| **FIFA Ranking (Men) / (Women)** | 읽기 | 순위(`Rank 29`, `Auto`는 자동 계산이라는 표시) |
| **Ranking points (Men) / (Women)** | **편집** `[− 1,576 +]` | 랭킹 점수 |

안내: "Editing points recalculates the ranking; nations pushed down change too." — **점수를 고치면 순위가 자동으로 다시 계산되고, 순위가 밀리는 다른 나라도 함께 바뀝니다.**

**예시**
| 하고 싶은 일 | 방법 |
|---|---|
| **한국을 FIFA 1위로** | 한국의 Ranking points (Men)를 현재 1위 국가보다 높게 입력 → 순위가 자동 재계산, 기존 국가들은 한 계단씩 밀림 |
| 여자 랭킹 조정 | Ranking points (Women) 동일 방식 |

## 4. Players 탭
![국가 선수 탭](../../images/06_nations/pc_nation_players.png)

그 국가 **국적 선수** 전체(그림: 189명). 표 열: Name · Position · Age · Nationality · Club · CA · PA · Rating · Growth rating. 열 제목으로 정렬하고 이름을 누르면 선수 상세로 갑니다. 레이팅 칸의 색 상자는 [Rating 탭](../02_players/15_relations_rating_regen.md)과 같은 색 기준입니다.

## 5. National teams 탭
![국가대표팀 탭](../../images/06_nations/pc_nation_nt.png)

대표팀 4개가 목록으로 나옵니다: **성인 남자 · U21 남자 · 성인 여자 · U21 여자**. 줄마다 `선수 n명 · rep(평판) · senior/U21`. 선수가 0명이면 비어 있는 대표팀입니다. 줄을 누르면 [대표팀 구단 상세](../04_clubs/11_kits_and_nt_squad.md)로 갑니다(명단 교체 · 스탭 배정은 거기서).

## 6. Clubs 탭
![국가 구단 탭](../../images/06_nations/pc_nation_clubs.png)

그 국가의 구단 표(Club · Type · League · Reputation · Players · Stadium). 구단을 누르면 구단 상세.

## 7. Competitions 탭
![국가 대회 탭](../../images/06_nations/pc_nation_comps.png)

그 국가에 속한 대회 표(Competition · Kind · Clubs in this nation). 대회가 없으면 `No competitions`.

## 8. 확인 수준
조회와 FIFA 랭킹 점수 편집은 PC 검증입니다. 랭킹이 게임 내 대표팀 선발·대진에 미치는 영향은 확인하지 않았습니다.
