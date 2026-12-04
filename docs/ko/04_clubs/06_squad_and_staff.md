# 구단 Squad · Staff · Transfers 탭

> **접근 경로**: **Club (구단)** › 구단 선택 › **Squad (n)** / **Staff (n)** / **Transfers** 탭  
> **지원 버전**: FMM26 / FMM27 (대표팀에는 Transfers 탭이 없고 `Staff moves`만 별도)

이 문서는 **구단에서 사람을 보고 · 사고 · 팔고 · 앉히는** 세 탭을 설명합니다.

# 1. Squad (선수단) 탭
![선수단 탭](../../images/04_clubs/pc_club_squad.png)

- 맨 위 `Squad of 40`(선수 수).
- **팀 고르기 칩**(하위팀이 있을 때만): `맨 시티` · `맨 시티 2군`. 체크한 팀의 선수를 **한 표에 합쳐** 보이고, 두 팀 이상 고르면 **Team** 열이 생깁니다. 대표팀은 같은 나라·성별의 성인·U21·U19 대표팀을 묶어 보여 줍니다.
- 표 기본 열: Name · Position · Age · Nationality · **CA**(그림은 CA 내림차순) · PA · Contract expires · **Status**. 이름을 누르면 선수 상세.
- **Status 열**: 불만 · 관심(Interest) · 은퇴 · 부상 · 이적(미래 계약) · 정지 중 해당하는 것을 `·`로 모두 표시. 해당이 없으면 `-`. 저장 전 편집도 반영됩니다. 컨디션은 넣지 않으며 열 설정에서 `Condition` 열을 켜면 따로 보입니다.
- ⚙ **열 설정**: 15개 열 중 고르기(Name 고정), 순서 변경. 후보: 이름 · 포지션 · 나이 · 국적 · 주발 · CA · PA · 레이팅 · 성장 레이팅 · 계약 만료 · 주급 · 상태 · 사기 · 컨디션 · 등번호 · 시장 가치. 설정은 앱에 저장됩니다.

### 빠른 수정 버튼 3개 (대표팀에는 없음)
| 버튼 | 하는 일 |
|---|---|
| **Extend contracts** | 지금 보이는 선수 전원의 **계약 만료일 +1년** |
| **Peak condition** | 컨디션 · 피로 정리, 부상 해소(선수 Status 탭 Quick reset과 같은 규칙) |
| **Ideal environment** | 사기 최고, 불만 해소, 경기 수 방식 정지 해소 |

- **확인창 없이 바로** 보이는 선수 전체에 적용되고 한 작업으로 변경 목록에 올라갑니다. 취소는 변경 목록에서 되돌립니다.
- 결과는 위쪽 안내 `n명 변경 · m명 해당 없음`. 내 감독 계약은 연장하지 않습니다.
- 대상은 **팀 고르기에서 체크한 팀**의 선수입니다(합쳐 보면 전부).
- 주장·부주장은 이 탭이 아니라 [전술 › 주장](07_tactics_drag.md)에서 편집합니다.

# 2. Staff (스탭) 탭
![스탭 탭](../../images/04_clubs/pc_club_staff.png)

카드마다 **직책 자리**와 앉은 사람, 계약 만료일이 표시됩니다.
| 카드 | 자리 |
|---|---|
| MANAGER | 감독 1 (그림: MSE 27, 2026.01.01) |
| COACHES · 4/4 | Assistant manager 1 + Coach 1~3(또는 4) |
| SCOUT | Scout 1~3 (대표팀은 최대 5까지) |
| PHYSIO | Physio 1~ |

- 오른쪽 위 **Extend contracts**: 이 구단 스탭 전원의 만료일 +1년(확인창 없음). 계약 행이 없는 스탭과 내 감독은 `해당 없음`으로 셉니다.
- **Staff moves**: 아래 [스탭 이적](#3-2-staff-moves-스탭-이적)으로 이동. 대표팀은 스탭 배정 단추로 감독·코치 5·스카우트 3·의료진 3 자리를 모두 배정·비울 수 있습니다.
- 이 탭에서 이름을 눌러 스탭 상세로 갑니다. 자리에 앉히는 일은 Transfers 탭에서 합니다.

# 3. Transfers (이적) 탭
위쪽 두 버튼: **Player transfers** / **Staff moves**. 모든 작업은 **[Add to changes]**로 변경 목록에 올리고, 상단 **Save**로 저장합니다(되돌리기는 변경 목록에서).

## 3-1. Player transfers (선수 이적)
세 열 구성입니다: **1. Choose player → 2. Action → 3. Contract/Loan terms**. 1열 위 토글로 방향을 고릅니다.
- **Move out a player** (이 구단 선수를 내보냄)
- **Sign a player** (다른 구단·자유계약 선수를 영입)

### (가) 이 구단 선수를 내보낼 때
![다른 구단으로 이적](../../images/04_clubs/pc_club_transfer_transfer.png)

`This squad`에서 선수를 고르면(검색창에 이름, 목록은 `포지션 · CA` 줄) 현재 소속·포지션·CA·급료·계약 만료가 채워지고 동작을 고릅니다.

| 동작 | 3열 입력 | 결과 |
|---|---|---|
| **Transfer to another club** | **Club**(🔍 선택) · Job(`Player`) · Weekly(주급) · Contract start · Contract expiry | 선수가 그 구단 소속, 새 계약 조건 |
| **Loan out** | **Loan club** · Loan start · Loan end · 소속·계약은 `Stays with the parent club`(그대로 유지) | 임대 보내기 |
| **Release** | 안내: 결과 `Free agent`(무소속 · 자유 계약) | 방출 |

![임대 보내기](../../images/04_clubs/pc_club_transfer_loan.png)
![자유계약 방출](../../images/04_clubs/pc_club_transfer_release.png)

- **이적료 칸은 없습니다.** 이적료를 걸어 협상하는 연출은 [Offers › 제안 추가](../05_offers/02_add_offer.md)에서 합니다.

### (나) 선수를 영입할 때
![선수 영입](../../images/04_clubs/pc_club_transfer_sign.png)

`Sign a player`로 바꾸면 1열 줄이 **Free agents · other club**(자유계약 · 타 구단 선수)이 되고 동작은 `Sign for this club` / `Loan in`입니다.
- **Sign for this club**: 3열 계약 조건(Club = 이 구단, Job, Weekly, 시작·만료일).
![임대 영입](../../images/04_clubs/pc_club_transfer_loanin.png)
- **Loan in**: **Parent club**(원 소속) · **Borrowing club**(이 구단) · Loan start · Loan end · **Wage share (this club)** %(급여 부담) · `Stays with the parent club`.
- 이 구단 선수단이 가득(40명)이면 `The squad is full` 경고가 뜨고 **Add to changes**가 비활성입니다. 한 명을 먼저 내보내세요.
- 임대 슬롯 한계 안내가 나올 수 있습니다.

## 3-2. Staff moves (스탭 이적)
![스탭 이적](../../images/04_clubs/pc_club_transfer_staff.png)

| 열 | 입력 |
|---|---|
| **1. Choose staff** | People(🔍 인물 검색, **해당 역할 보유자만 후보**) → 이름 · 현재 소속 · 역할 · 현재 급여 · 계약 만료 표시 |
| **2. Role · Position** | **Role**(Manager/Coach/Scout 등) · **Position**(`Choose a position`으로 자리 지정) · 이 직책 정원 `Coaches 4/4` |
| **3. Contract terms** | Club(이 구단) · Job · Weekly · Contract start · expiry |

- 안내: **"Picking an occupied position dismisses that person."** — **사람이 있는 자리를 고르면 그 사람은 해고됩니다.**
- 경고: 대상이 다른 구단 소속이면 "Currently at 〇〇. Hiring will vacate their staff (or manager) slot there." — **고용하면 그 구단의 스탭(또는 감독) 자리가 비워집니다.**
- 선수(선수 기록 보유자)를 코치·감독·수석으로 앉히면 계약 직무가 **선수 겸**(코치 · 감독 · 수석 코치)으로 설정됩니다. 스탭은 직책 고유 코드가 됩니다.
- **내 감독 본인**의 직책 변경(무직 · 구단 · 대표팀 · 겸직)은 일반 스탭 고용과 별도 규칙을 씁니다. 대상 선택과 경고를 화면에서 확인하세요.

## 4. 활용 예시
| 하고 싶은 일 | 방법 |
|---|---|
| **에이스를 라이벌에게 보내기** | Move out › Transfer to another club › Club 선택 › Add to changes → Save |
| **유망주를 임대 보내기** | Loan out(시작 · 종료일) |
| FA 스타를 우리 팀으로 | Sign a player › Sign for this club(주급 · 계약 기간) |
| 전체 팀 계약 연장 | Squad › Extend contracts |
| 코치진 보강 | Staff moves › 무소속 코치 선택 › 자리 지정 |
| 감독 교체 | Staff moves › Role Manager, 자리 지정(현 감독은 해고) |

## 5. 확인 수준
이적 · 임대 · 방출 · 스탭 배정은 PC 검증이며 일부는 게임 로드 검증이 있습니다(자유계약 방출, 스탭 배정 로드). 임대·영입 조건이 게임 내 이적 시스템과 완전히 같은지는 사례별로 확인하세요.
