# 세트피스 · 주장 (Tactics 탭의 Set pieces / Captain)

> **접근 경로**: **Club (구단)** › **Tactics** 탭 › `Set pieces` / `Captain`  
> **지원 버전**: FMM26 / FMM27

## 1. Set pieces (세트피스) — 내 구단만
경기장 위 **구역 6곳**을 눌러 오른쪽 패널에서 그 구역의 지침이나 전담 선수를 편집합니다.

| 구역 | 내용 |
|---|---|
| **Attacking · Left / Right** | 코너 · 측면 프리킥 → **Instructions**(지침) ⇄ **Takers**(전담 선수) |
| **Direct free kick** | 전담 선수 |
| **Penalties** | 전담 선수 |
| **Defending · Left / Right** | 수비 지침 |

### 1-1. Instructions (공격 좌·우)
![공격 세트피스 지침](../../images/04_clubs/pc_club_tactics_set_set.png)

| 항목 | 선택지 |
|---|---|
| **Aim**(목표 지점) | Near post / Centre / Far post |
| **Delivery type** | Inswinger / Outswinger |
| **Commitment**(투입 인원) | Defend transition / Balanced / Stay high |

안내: "Left and right share the same instructions. There is only one set piece set per game, so it carries over even if you change clubs." — **좌·우 지침은 같은 값을 공유하고, 세트피스 세트는 게임 전체에 하나뿐이라 구단을 옮겨도 이어집니다.**
수비 구역은 **마크 방식 · 골포스트 수비 · 투입 인원** 지침입니다.

### 1-2. Takers (전담 선수)
![전담 선수](../../images/04_clubs/pc_club_tactics_set_taker.png)

- 구역별 **최대 5명**. 표 열: Player name · **Foot** · **Set pieces**(능력) · **Crossing**(능력 등 구역에 필요한 능력). 줄 오른쪽 ✕로 삭제, 목록 아래에서 추가.
- 자동 선택 버튼 3종: **Pick inverted foot**(역발) · **Pick natural foot**(주발) · **Pick by ability**(능력순). 직접 프리킥 · 페널티는 **능력순만** 있습니다.
- 전담 선수 목록 4개(페널티 · 왼쪽 · 오른쪽 · 직접 프리킥)를 지원합니다. 대표팀용 세트와 목록 4~10은 손대지 않습니다.
- 확인 수준: PC 검증. 설정 13개 세이브에서 한 곳씩 구조를 확인했습니다.

## 2. Captain (주장) — 모든 구단
![주장 하위 탭](../../images/04_clubs/pc_club_tactics_cap.png)

### 왼쪽 STARTERS AND SUBSTITUTES
선발·교체 선수를 점수순으로 보여 주는 표입니다.

| 열 | 뜻 |
|---|---|
| Leadership | 리더십 능력치 |
| Hierarchy | 팀 내 위계(Team leaders / Influential …) |
| Social groups | 사회 집단(Core 등) |
| Age · Years | 나이 · 구단 근속 연수 |
| **Score** | 점수는 리더십 · 위계(20) · 사회 집단(15) · 나이(15) · 근속(10)을 합산한 값(화면 안내 기준). 게임의 자체 선정과 다를 수 있음 |

### 오른쪽 CAPTAIN
- **C 1**(주장) · **V 2**(부주장) · 3 · 4 · 5 순번 칸. 칸마다 `Tap a player to add`로 선수를 눌러 넣고, 이미 앉은 선수는 ✕로 뺍니다.
- **Auto select**로 점수 상위 5명이 자동 선발됩니다.
- 순번 1·2가 **구단의 주장·부주장**입니다(예전 Info 탭의 주장단 카드를 이곳으로 옮겼습니다).

## 3. 활용 예시
| 하고 싶은 일 | 방법 |
|---|---|
| **킥 전문 선수에게 프리킥 맡기기** | Set pieces › Direct free kick › 선수 추가 |
| 코너를 **인스윙거**로 | Attacking Left › Instructions › Delivery type |
| 리더십이 높은 선수를 주장으로 | Captain › 표에서 점수 상위 선수 선택 또는 Auto select |
| 주장·부주장 바꾸기 | C 1 / V 2 칸 교체 |

## 4. 확인 수준
PC 검증입니다. 게임에서 전담 선수 순서·지침이 그대로 쓰이는지는 검증하지 않았습니다.
