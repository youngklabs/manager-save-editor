# 부상 · 불만 · 정지 · 경고 추가 팝업

> **접근 경로**: **Players (선수)** › 선수 선택 › **Status** 탭 › 각 카드의 추가 버튼  
> **지원 버전**: FMM27
> 카드 전체 설명은 [Status 탭](12_status_and_recovery.md)에 있습니다. 이 문서는 **추가 팝업 4종**(부상 · 불만 · 정지 · 경고)을 하나씩 자세히 설명합니다.

## 0. 먼저 알아 둘 것
| 팝업 | 여는 곳 | 하는 일 |
|---|---|---|
| **Add injury** | INJURY 카드 › **Add injury** | 선수에게 부상을 새로 만듭니다 |
| **Add complaint** | COMPLAINTS 카드 › **Add complaint** | 불만 종류를 여러 개 골라 켭니다 |
| **Add suspension** | SUSPENSIONS · BOOKINGS 카드 › **Add suspension** | 대회를 골라 출장 정지 경기 수를 만듭니다 |
| **Add booking** | 같은 카드 › **Add booking** | 대회를 골라 경고 누적(카드 수)을 시작합니다 |

- 팝업에서 **Add**를 눌러도 **바로 파일에 저장되지 않습니다.** 선수 화면에 "추가 예정" 줄이 생기고, 상단 **Save**를 눌러야 세이브에 기록됩니다. 추가 예정 줄에는 **Undo**(되돌리기)가 붙어 저장 전에는 취소할 수 있습니다.
- 팝업의 값 범위를 벗어나는 입력은 거부됩니다.

## 1. Add injury (부상 추가)
![부상 추가 팝업](../../images/02_players/pc_dlg_injury_add.png)

| 항목 | 설명 |
|---|---|
| **Body part** | 부위 목록. 위 그림은 `Foot / Ankle` |
| **Kind** | 선택한 부위에 속한 부상 종류. 위 그림은 `twisted ankle`. 종류는 약 83종이며 이름은 추정 번역입니다 |
| **Start date** | 부상 시작일. 기본값은 게임의 현재 날짜(그림: 2026-08-22). 달력 아이콘으로 바꿉니다 |
| **Total days out** | 총 결장일. `[− 15 +]` 로 조절 |
| 안내 줄 | 이 종류의 기본 결장일과 **최대 +25일 편차**를 보여 줍니다(그림: 기본 15일) |

- 팝업 아래 안내: **"Adding lowers both condition values to 90% or less, and the injury progresses from the game date."** — 부상을 추가하면 컨디션 두 값이 90% 이하로 내려가고, 부상은 게임 날짜부터 진행됩니다.
- 이미 부상 중인 선수는 부상 카드가 상세 행으로 바뀌므로, 먼저 **Clear injury**로 해소한 뒤 다시 추가하는 흐름입니다.

**예시**
| 하고 싶은 일 | 입력 |
|---|---|
| 에이스를 **2주 쉬게** 만들기(연출) | Body part `Foot / Ankle` › Kind `twisted ankle` › Total days out `14` |
| **장기 부상**(시즌 아웃) 만들기 | 같은 방법으로 Total days out을 `200` 이상 |
| 이미 걸린 부상의 **남은 기간만 조정** | 추가 팝업이 아니라 [Status 탭](12_status_and_recovery.md)의 **Days remaining** 사용 |

**확인 수준**: 부상 추가·해소는 사용자가 게임에서 확인했습니다.

## 2. Add complaint (불만 추가)
![불만 추가 팝업](../../images/02_players/pc_dlg_unhappy_add.png)

체크박스 목록에서 **여러 개를 동시에** 고를 수 있고, 목록은 스크롤됩니다. 설명 문구는 없고 이름만 보입니다. 그림의 위쪽 항목은 다음과 같습니다.

`Wants a transfer` · `Wants new contract` · `Wants playing time` · `Mindful of media/fans` · `Overwork/injury worry` · `Training complaint` · `Feels pushed out` · `Wants higher league` · `Lacks manager support` · `Manager attitude/treatment` · `Training criticism` …

- 추가 가능한 종류는 **35개**입니다. 게임이 단계·유도용으로 자동 관리하는 8종은 목록에 없고, 해소만 가능합니다(Status 탭 COMPLAINTS의 **Cleared** 버튼).
- **계약이 없는 선수**는 **Add complaint** 버튼이 비활성입니다.
- 추가하면 선수 계약의 불만 비트가 켜지고 **기분값이 −50 이하로 낮아집니다.** 게임이 일일 처리에서 이 값을 다시 지울 수 있습니다.

**예시**
| 하고 싶은 일 | 선택 |
|---|---|
| 선수가 **이적을 요구**하는 상황 만들기 | `Wants a transfer` |
| 재계약 협상 연출 | `Wants new contract` |
| 주전 경쟁 불만 연출 | `Wants playing time` + `Feels pushed out` |

**확인 수준**: `Wants a transfer`(비트 0)를 추가한 세이브가 폰 게임에서 열리고 "팀을 떠나는 것을 고려 중" 안내가 표시되는 것까지 확인했습니다. 다른 항목은 PC 검증 단계입니다. 기분값(−50)이 게임 사기 표시에 바로 반영되지는 않았습니다.

## 3. Add suspension (정지 추가)
![정지 추가 팝업](../../images/02_players/pc_dlg_ban_add.png)

| 항목 | 설명 |
|---|---|
| **Competition** | **Choose competition** 드롭다운. 맨 위에 선수 소속 기준 **★ 소속 국가 대회 전체 › ★ 소속 리그 › ★ 컵**이 고정되고, 아래로 대륙 › 나라 › 개별 대회 순서입니다 |
| **Suspension games** | 정지 경기 수 `[− 1 +]`, **1~20** |
| 안내 줄 | "Served matches start at 0 and the date is the game's current date." — 소화한 경기는 0부터 시작하고 날짜는 게임의 현재 날짜입니다 |

- **같은 범위에 이미 정지가 있으면 경고가 표시**되고 **Add**가 꺼집니다.
- 선수 한 명이 가질 수 있는 정지 항목은 **최대 6건**입니다.
- 나라 전체나 대륙을 고르면 그 범위의 모든 대회에 적용되는 정지가 됩니다.

**예시**
| 하고 싶은 일 | 선택 |
|---|---|
| 리그 **3경기 출장 정지** | Competition `★ 소속 리그`, games `3` |
| 컵대회만 정지 | `★ 컵`, games `1` |
| 그 나라 **모든 국내 대회** 정지 | `★ 소속 국가 대회 전체`, games `5` |

**확인 수준**: 슈퍼컵·리그 정지 추가는 사용자가 폰에서 반영을 확인했습니다. 대륙·나라 단위 확장은 PC 검증까지입니다. 정지 삭제는 로드 안전까지만 확인했습니다.

## 4. Add booking (경고 추가)
![경고 추가 팝업](../../images/02_players/pc_dlg_booking_add.png)

| 항목 | 설명 |
|---|---|
| **Competition** | 경고가 쌓일 대회를 고릅니다. 정지 추가와 같은 목록 구조입니다 |
| **Starting cards** | 시작 카드 수 `[− 1 +]`, **1~9** |

- 경고는 **대회의 경고 규칙 번호**에 붙습니다. 규칙이 없는 대회(진행 중인 대회가 없는 나라 등)를 고르면 "이 대회는 경고 규칙이 없어 추가할 수 없습니다" 안내가 뜨고 **Add**가 꺼집니다.
- 같은 규칙에 이미 경고가 있거나 추가 예정이면 경고가 표시되고 **Add**가 꺼집니다.
- `○○ 국내 대회 전체`를 고르면 그 나라의 경고 규칙 전부(리그·컵·슈퍼컵 등)에 하나씩 추가됩니다. 대륙 대회는 챔피언스리그 같은 나라 없는 대회에 추가됩니다.
- 한 선수에게 경고 항목은 **최대 8개**까지 쌓입니다.

**예시**
| 하고 싶은 일 | 선택 |
|---|---|
| 다음 경고 한 장이면 정지되는 상태 만들기 | 리그 선택, Starting cards를 리그의 정지 기준보다 한 장 적게 |
| 챔피언스리그 경고 누적 시작 | 대륙 대회 선택, cards `2` |

**확인 수준**: 게임 화면에 경고 카드 수가 표시되지 않아 **게임 검증은 불가**합니다. 추가본 2개가 로드되는 것까지 확인했습니다.

## 5. 팝업 이후 흐름
1. 팝업에서 **Add** → 카드에 "추가 예정" 줄.
2. 필요하면 줄의 **Undo**로 취소.
3. 상단 **Save**로 세이브에 기록 → 게임에서 불러와 확인.

> 여러 선수에게 같은 정지·경고를 넣는 대량 작업은 지원 범위가 다르므로 [선수 다중수정](04_bulk_edit.md)의 항목 목록을 먼저 확인하세요.
