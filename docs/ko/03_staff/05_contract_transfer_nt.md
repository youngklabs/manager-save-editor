# 스탭 Contract 탭: 소속 구단 · 구단 직무 · 대표팀 · 급료

> **접근 경로**: **Staff (스탭)** › 스탭 선택 › **Contract** 탭  
> **지원 버전**: FMM26 / FMM27

## 1. 먼저 알아 둘 것 — "소속"은 직책 칸 기준입니다
스탭의 소속과 직무는 **계약 표가 아니라 구단의 직책 칸**(감독칸 · 스탭 칸 · 대표팀 칸)으로 판정합니다. 그래서 계약 표에 구단이 있어도 그 구단의 어느 칸에도 앉아 있지 않으면 **`Free agent`(무소속)**로 나옵니다.

| 칸 위치 | 구단 직무 표시 |
|---|---|
| 감독칸 | Manager |
| 스탭 0번 | Assistant manager (수석 코치) |
| 스탭 1~4번 | Coach |
| 스탭 5~7번 | Scout |
| 스탭 8~10번 | Medical staff |
| 감독칸·스탭 칸에 함께 있음 | 감독 하나로 봄 |
| 칸에 있는 선수가 겸임 코드 3 · 17 · 21 | Player-Coach · Player-Manager · Player-Assistant manager |

## 2. 화면 구성
![구단 소속 코치의 Contract 탭](../../images/03_staff/pc_staff_coach_contract.png)

| 카드 | 항목 | 편집 |
|---|---|---|
| **CLUB · PERIOD** | **Club**(소속 구단 · 누르면 구단 화면) · **Club job** · **Joined**(입단일) · **Contract start** · **Contract expiry** | 만료일만 편집(달력) |
| **NATIONAL TEAM** | **National team**(소속 대표팀) · **National team job** | 읽기 전용 |
| **WAGES** | **Weekly**(주급). 옆에 읽기 쉬운 환산(`₩37.52K / wk`) | 편집 |

- 급료 카드 제목의 딱지(`KOREAN WON · WEEKLY WAGE`)는 설정에서 고른 통화·급료 기준입니다([설정 › 표시·단위](../08_settings/01_display_and_units.md)).
- **National team job**에는 `선수 겸`이 붙지 않습니다(대표팀 칸 위치로만 판정: 감독/코치/스카우트/의료진).

## 3. 상황별 화면
### 3-1. 대표팀만 맡은 스탭
![대표팀 스카우트의 Contract 탭](../../images/03_staff/pc_staff_ntonly_contract.png)

구단 칸에는 없고 대표팀 칸에만 있으면 Club은 `Free agent`, **National team**은 국기와 국가명, National team job은 `Scout`처럼 나옵니다. 머리 띠도 **대표팀 색**이고 `(스페인 National team)` 형태로 표시됩니다. 구단과 대표팀을 둘 다 맡으면 구단이 우선입니다.

### 3-2. 무소속인데 계약 행이 있는 스탭
![무소속 스탭의 Contract 탭](../../images/03_staff/pc_staff_free_contract.png)

Club · Club job · National team이 모두 `Free agent`여도 **계약 행(입단일 · 계약 시작/만료 · 급료)은 그대로 보이고 편집할 수 있습니다**(그림: 만료 2027-06-30, 주급 ₩37.52K). 직책이 없어서 소속은 비어 보일 뿐입니다.

### 3-3. 내 감독
![내 감독의 Contract 탭](../../images/03_staff/pc_staff_manager_contract.png)

사용자 본인은 Club job이 `Manager (you)`이고, 급료가 0이면 경고가 뜹니다: "If the wage is 0, the game shows value "Free" and contract expiry "-". Enter the wage and the expiry date together." — **급료와 만료일은 함께 입력**하세요. 한쪽만 채우면 게임이 `Free` / `-`로 표시합니다.
내 감독의 **직책 자체**(무직 · 구단 · 대표팀 · 겸직)를 바꾸는 것은 이 탭이 아니라 [구단 › Transfer 탭](../04_clubs/06_squad_and_staff.md)의 직책 변경 기능입니다.

### 3-4. 심판
![심판의 Contract 탭](../../images/03_staff/pc_staff_referee_contract.png)

심판에게는 계약이 없습니다. 소속·대표팀은 `Free agent`, 날짜는 `-`, 급료 카드는 "Referees have no contract." 안내만 보입니다.

## 4. 이 탭에서 못 하는 것과 대신 쓰는 곳
| 하고 싶은 일 | 어디서 |
|---|---|
| 스탭을 **다른 구단으로 이적** / 직책 앉히기 | 구단 상세 › **Transfer** 탭 › 스탭 이적. 이때 역할 보유자만 후보로 나옵니다 |
| **대표팀 스탭**으로 배정 | 같은 곳(대표팀 스탭 배정). 국가 화면의 팀 구성에서도 확인 |
| 한 명의 역할 바꾸기 | [Personal 탭](04_profile_and_roles.md) 역할 카드 |
| 여러 명의 계약 연장 | [스탭 다중수정](02_bulk_edit.md) `+1/+3/+5 yr extension` |

## 5. 활용 예시
| 하고 싶은 일 | 방법 |
|---|---|
| 코치 **재계약** | Contract expiry를 3년 뒤 날짜로, 필요하면 Weekly를 인상 |
| 급료 **0인 스탭 정리** | Weekly와 Contract expiry를 **함께** 입력 |
| 계약이 끝난 스탭을 FA처럼 | 만료일을 과거로 둠(진행 시 계약 만료 처리될 수 있음) |

## 6. 확인 수준
조회·급료·만료일 편집은 PC 검증입니다. 스탭 이적·대표팀 배정은 구단 문서의 검증 수준을 따릅니다. 게임에서 값이 그대로 유지되는지는 사례별로 확인하세요.
