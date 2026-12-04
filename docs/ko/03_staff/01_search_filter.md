# 스탭 목록 · 검색 · 필터 · 열 설정

> **접근 경로**: 좌측 메뉴 **Staff (스탭)**  
> **지원 버전**: FMM26 / FMM27

## 1. 이 화면에서 할 수 있는 것
세이브에 있는 **감독 · 코치 · 스카우트 · 의료진 · 선수 겸 스탭 · 심판**을 **한 목록**에서 찾습니다. 심판도 같은 목록에 들어 있고 역할이 `Referee`로 표시됩니다.

![스탭 목록](../../images/03_staff/pc_list_staff.png)

- 왼쪽: **Search staff** 검색창 + **FILTERS**(Add filter / Add condition / Remove condition).
- 오른쪽: `Result 9,225 staff` 표. 열 제목을 누르면 정렬되고, 오른쪽 위에 **Bulk edit**(다중수정)과 ⚙(열 설정)이 있습니다.
- 행을 누르면 [스탭 상세](04_profile_and_roles.md)가 열립니다.

## 2. 기본 열의 뜻
| 열(영어 UI) | 값 | 주의 |
|---|---|---|
| **Name** | 이름 | |
| **Role** | Manager · Coach · Scout · Medical staff · Referee 등 | 한 사람이 역할 여러 개를 가질 수 있어 `Manager · Coach`처럼 나옴 |
| **Age** | 나이 | |
| **Nationality** | 국적 | |
| **Club** | **소속 구단** | 구단 직무 칸에 앉아 있는 구단만 표시. 칸이 없으면 `Free agent`(무소속)이고, 계약 표에 구단이 있어도 여기엔 나오지 않음 |
| **Club job** | **구단 직무** | 감독 / 수석 코치(Assistant manager) / 코치 / 스카우트 / 의료진 / 선수 겸 코치·감독·수석 코치. 칸 위치로 판정 |
| 그 밖의 열 | 소속 대표팀 · 대표팀 직무 · 배지 · 적성 · CA (Manager) · PA (Manager) 등 | ⚙ 열 설정에서 켭니다 |

> 가장 흔한 오해: **계약 구단과 소속 구단은 다릅니다.** 이 화면의 Club은 "그 구단의 감독칸·스탭칸에 실제로 앉아 있는가"를 기준으로 합니다. 계약 구단은 상세의 Contract 탭에서만 보입니다. 예) 계약은 일본 구단에 남아 있지만 어느 구단 직책 칸에도 없는 코치는 `Free agent`로 나옵니다.

## 3. 이름 검색
왼쪽 위 **Search staff**에 글자를 넣으면 이름·성·통칭 부분 일치로 즉시 걸러집니다. 한글 이름은 한글화한 세이브에서만 한글로 검색됩니다.

## 4. 필터 추가
**Add filter**를 누르면 항목 선택 창이 열립니다.

![스탭 필터 항목 선택](../../images/03_staff/pc_filter_ent_staff_picker.png)

- 위쪽 대분류 탭: **All · Personal · Attributes · Contract · Relations**. 검색창으로 항목 이름을 바로 찾을 수도 있습니다.
- 항목을 누르면 조건 줄이 생기고 비교 방식(이상/이하/같음/포함 등)과 값을 고릅니다. 조건 줄 오른쪽 **x**로 삭제합니다.
- 조건을 여러 개 두면 **AND**, **Add condition**으로 만든 다른 상자는 **OR**입니다. 규칙은 선수 필터와 같으므로 [필터 AND/OR](../02_players/02_filter_and_or.md)를 참고하세요.

### 4-1. 필터 항목 전체 (43개)
| 대분류 | 항목 | 입력 | 설명 |
|---|---|---|---|
| Personal | Name | 문자 | 표시 이름 / 이름 / 성 / 통칭 중 골라 비교 |
| | ID | 숫자 | ID와 UID는 서로 다른 값 |
| | Date of birth · Age | 날짜 · 숫자 | |
| | Nationality · Other nationalities | 국가 | 추가 국적은 하나라도 / 모두 / 없음 |
| | Gender | 선택 | |
| | Spoken languages | 언어 | |
| | Also a player | 예/아니오 | 선수 기록도 가진 사람 |
| | Role | 포함 · 불포함 · 일치 | 선수·감독·코치·스카우터·의료진·심판. `일치`는 고른 역할**만** 가진 사람 |
| Attributes › Personality | 성격 8종 | 숫자 1~20 | 모든 역할 공통 |
| Attributes › Manager | CA · PA · Reputation(3종) · Formation | 숫자 / 대형 12종 | 감독 기록이 없는 사람은 값 없음 |
| Attributes › Coach | Specialism(7) · Badge(3) · Aptitude(4) · Trainable preferred moves | 선택 / 포함 목록 | 마지막 항목은 계산값(전문·배지·기록번호로 결정) |
| Attributes › Scout | Specialism(4) · Badge(3) · Aptitude(4) | 선택 | |
| Attributes › Medical | Specialism(2) · Badge(3) · Aptitude(4) | 선택 | |
| Attributes › Referee | CA · PA · Reputation · 능력 6종 · 국제 심판 · 등급 · 담당 대회 | 숫자 / 예·아니오 / 목록 | 감독 CA·PA와 **별개** 값 |
| Contract | Club job (9종) · National team job (4종) | 같음/아님 | 칸 위치 기준 |
| | Club · National team | 포함/불포함 | 소속(칸 기준) |
| | Contract start · expiry · Wage | 날짜 / 금액 | |
| Relations | 좋아하는/싫어하는 구단 · 인물 | 포함/불포함 | 선수 필터와 같은 항목 |

- 해당 역할 기록이 **없는 사람**은 그 역할 항목의 비교에 걸리지 않습니다(포함·불포함 모두). 예) `Specialism (Coach)` 필터는 코치만 대상입니다.
- 세이브에서 읽지 못한 항목은 비활성(회색)입니다.

### 4-2. 필터 사용 예시
| 하고 싶은 일 | 조건 |
|---|---|
| **무소속 스탭 찾기**(영입 후보) | `Club job` 같음 `Free agent` |
| 우리 구단 코치진만 | `Club` 포함 `우리 구단` + `Role` 포함 `Coach` |
| **감독 중 CA 150 이상** | `Role` 포함 `Manager` + `CA (Manager)` 이상 `150` |
| 골드 배지 골키퍼 코치 | `Badge (Coach)` 같음 `Gold` + `Specialism (Coach)` 같음 `Goalkeeper` |
| 계약이 곧 끝나는 스탭 | `Contract expiry` 이전 `2027-01-01` |
| 특정 선호 플레이를 가르칠 수 있는 코치 | `Trainable preferred moves` 포함 `원하는 플레이` |
| 이탈리아 출신 심판 | `Role` 포함 `Referee` + `Nationality` 같음 `Italy` |

## 5. 열 설정 (⚙)
![열 설정](../../images/03_staff/pc_staff_columns_sheet.png)

- 열 후보는 위 필터 항목에서 자동으로 만들어지며, 배지·적성 같은 표 전용 열이 더해집니다.
- 체크는 **임시 값**이고 **적용**을 눌러야 반영됩니다. 같은 항목 중복은 안 되고 **Name** 열은 고정입니다.
- 역할이 없는 사람의 칸은 `-`로 보입니다. 설정은 저장됩니다.

## 6. 목록에서 이어지는 기능
- [스탭 다중수정](02_bulk_edit.md): 지금 목록 전체를 한꺼번에 고칩니다.
- 새 스탭을 구단에 앉히는 일은 [구단 › Transfer 탭](../04_clubs/06_squad_and_staff.md)에서 합니다.

## 7. 확인 수준
목록·필터·열 설정은 PC에서 검증했고, 일부 화면(구단/대표팀 로고, 국기)은 폰에서도 확인했습니다. 게임 검증 대상이 아닌 조회 기능입니다.
