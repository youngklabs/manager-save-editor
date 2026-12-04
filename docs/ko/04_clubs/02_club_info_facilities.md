# 구단 Info 탭: 머리 · 이름 · 리그 · 평판 · 시설 · 관중 · 하위팀

> **접근 경로**: **Club (구단)** › 구단 선택 › **Info** 탭 (첫 번째 탭)  
> **지원 버전**: FMM26 / FMM27

## 1. 상세 화면의 공통 머리
![구단 Info 탭 전체](../../images/04_clubs/pc_club_info_tall.png)

머리는 모든 탭에서 같습니다.
- 로고 · **구단 이름 (약칭, 코드)** · 오른쪽 **Reputation / Players / Avg CA** 상자.
- **같은 가족의 다른 팀 칩**(그림: `맨 시티 2군`). 누르면 보던 탭 그대로 그 팀으로 이동합니다. 하위팀은 자기 로고가 없으면 A팀 로고를 씁니다.
- 아래 줄: 국가 · 리그 · 경기장 · 감독.
- 탭(일반 구단): **Info · Finances · Squad (n) · Staff (n) · Tactics · Dynamics · Transfers · Board · Relations · Colours · Kits**. 대표팀은 Finances·Dynamics·Transfers·Board 없이 **명단 교체** 탭이 들어갑니다.

## 2. 카드 구성 (3열)
### 열 1 — CLUB LOGO · BASIC INFO
| 항목 | 편집 | 설명 |
|---|---|---|
| **Club logo** | Add / Edit / Delete | FMF 그래픽 연동 후 사용(미연동이면 안내문). 대표팀은 국기 고정 |
| **Full name · Short name · Abbreviation** | 편집 | 정식 이름 · 짧은 이름 · 약칭. 모든 클럽(대표팀 제외)에서 가능. 안내: **2군 이름이 "새 이름 2군"으로 따라감** |
| **Code** | 읽기 | 구단 코드(예 `MCI`). 연관 값이 많아 쓰기를 막아 둠 |
| **Nation · Based nation** | 읽기 | 국가 · 기반 국가 |
| **Club ID · UID** | 읽기 | 서로 다른 번호 |
| **Type** | 읽기 | 예: `Regular club · First team · Men` |

### 열 2 — LEAGUE · REPUTATION · FACILITIES · ATTENDANCE
| 항목 | 편집 | 설명 |
|---|---|---|
| **League · Last season league** | 읽기 | 현재 · 지난 시즌 리그. 리그를 바꾸려면 [대회 › 클럽 교환](../07_competitions/02_club_swap.md) |
| **League position · Other division · position** | 읽기 | 리그 순위와 다른 디비전 정보 |
| **Reputation (0–10,000)** | 편집 | 구단 명성 |
| **Training** | 편집 | 훈련 시설 0~20 (옆 딱지가 등급 이름, 그림: `State of the art`) |
| **Youth (0–20)** | 편집 | 유소년 시설 (그림: `Top`) |
| **Attendance Average / Minimum / Maximum** | 편집 | 평균 · 최소 · 최대 관중 (0~65,535) |

### 열 3 — HOME STADIUM · PARENT / RESERVE TEAM
| 항목 | 편집 | 설명 |
|---|---|---|
| **Stadium** | 선택 | 경기장 목록에서 고름. 오른쪽 ↗ 아이콘이 [경기장 팝업](03_stadium_popup.md)을 엽니다 |
| **Name · Capacity · Expansion capacity** | 편집 | 경기장 자체 값 |
| **Parent team · Main reserve team · Reserve teams** | 읽기 | 상위 팀과 하위 팀 목록(누르면 이동) |

## 3. 하위팀(2군·B팀) 화면
![하위팀 Info 탭](../../images/04_clubs/pc_club_info_sub.png)

하위팀은 같은 틀을 쓰지만 **Stadium: None**처럼 경기장이 없을 수 있고(회색 ↗), 머리 칩이 A팀(`맨 시티`)을 가리킵니다. 선수 수·평균 CA는 하위팀 자신의 값입니다(그림: 11명 / 93).

## 4. 활용 예시
| 하고 싶은 일 | 방법 |
|---|---|
| **약팀을 강팀으로 만들기** | Reputation 9,000 이상 + Training 20 + Youth 20 (효과는 게임에서 직접 확인하지 않음) |
| 관중 값을 경기장에 맞추기 | Attendance Average를 경기장 Capacity 이하로 올림 |
| 구단 이름 한글화 | Full / Short name 입력(2군 이름이 자동 연동) |
| 홈 경기장 교체 | Stadium 선택 후 필요하면 팝업에서 수용 인원 수정 |
| 여러 구단에 같은 시설 등급 | [다중수정](01_search_filter_bulk.md) 훈련·유소년 시설 |

## 5. 확인 수준
기본 정보·평판·시설·관중 편집은 PC 검증입니다. 코드 편집과 상위/하위 팀의 변경·추가는 연관 값 분석이 끝나지 않아 **지원하지 않습니다**. 시설·평판 값이 게임 내 결과에 미치는 효과는 직접 확인하지 않았습니다.
