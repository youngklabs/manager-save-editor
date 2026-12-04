# Positions & Preferred Moves 탭: 포지션 · 발 · 추천 역할 · 선호 플레이

> **접근 경로**: **Players (선수)** › 선수 선택 › **Positions & Preferred Moves** 탭  
> **지원 버전**: FMM26 / FMM27 (선호 플레이 카드는 선호 플레이 표를 읽은 세이브에서만 표시)

## 1. 이 탭으로 할 수 있는 것
- 선수가 **어느 포지션을 얼마나 잘 뛰는지**(숙련도)를 포지션 맵의 점을 눌러 바꿉니다.
- **왼발·오른발** 능력을 고칩니다.
- 게임이 **추천하는 역할**을 기준 구단별로 확인합니다(읽기 전용).
- 약 50개의 **선호 플레이**(Preferred Moves, 예: Cuts Inside, Shoots From Distance)를 켜고 끕니다.

![Positions & Preferred Moves 탭 상단](../../images/02_players/pc_position.png)

## 2. 포지션 맵과 숙련도

### 2-1. POSITION MAP
녹색 피치 위에 포지션 점들이 있습니다. **점을 누를 때마다** 숙련 단계가 아래 순서로 순환합니다.

`None → Awkward → Unconvincing → Competent → Accomplished → Natural(주 포지션) → (다시 None)`

| 단계 | 색(범례) | 대략의 뜻 |
|---|---|---|
| **Natural** | 초록 | 주 포지션. 점 안에 숫자 `20`이 표시 |
| **Accomplished** | 연두 | 능숙 |
| **Competent** | 노랑 | 가능 |
| **Unconvincing** | 주황 | 미숙 |
| **Awkward** | 빨강 | 어색 |

- 포지션 점은 GK · SW · DL · DC · DR · DML · … · ST 등 **15개 포지션**입니다.
- **주 포지션(Natural)은 여러 개**일 수 있고, 머리 영역 오른쪽 피치에도 같은 점으로 반영됩니다.

### 2-2. POSITION RATINGS (1–20)
오른쪽 목록은 15개 포지션을 **숫자(1~20)로 직접** 편집하는 칸입니다. 점을 누르는 것과 같은 값을 다루며, 주 포지션 줄 끝에는 초록 점이 찍힙니다. 정확한 값을 넣고 싶을 때는 이쪽이 편합니다. 예) 스트라이커가 윙어도 보게 하려면 `Left winger`/`Right winger`를 15 안팎으로.

### 2-3. FEET (발)
**Left foot / Right foot** `1–20`. 위 그림은 왼발 20 / 오른발 11인 선수입니다. 양발 선수로 만들려면 둘 다 높게 줍니다. 머리 영역의 `Left foot`/`Right foot` 표시도 같은 값입니다.

### 2-4. SUMMARY
읽기 전용: **Natural**(주 포지션 이름)과 **Main positions**(주 포지션 개수). 값을 바꾸면 즉시 갱신됩니다.

## 3. GAME RECOMMENDED ROLE (게임 추천 역할) — 읽기 전용
![추천 역할과 선호 플레이](../../images/02_players/pc_position_lower.png)

- 선수의 **능력치·포지션을 게임의 역할 점수식에 넣어** 포지션별로 가장 맞는 역할을 보여 줍니다(예: Striker → Complete Forward).
- **My club basis / Own club basis** 토글로 기준 구단을 바꿉니다. 기준 구단의 평판에 따라 추천이 달라지며, `Reference club`에 지금 기준 구단이 표시됩니다. **My club basis**는 내가 맡은 구단, **Own club basis**는 선수가 속한 구단입니다.
- 이 추천은 게임 원식으로 계산하며 폰에서 4명을 게임 화면과 대조해 일치를 확인했습니다. 상세한 점수는 [Rating 탭](15_relations_rating_regen.md)에서 봅니다.

## 4. PREFERRED MOVES (선호 플레이)
- 칩을 눌러 **켜고 끕니다**. 켜진 칩은 초록 테두리와 굵은 글씨입니다(위 그림: Gets Into Opposition Area, Runs The Channels, Places Shots, Plays One-Twos …).
- 같은 선수에 대해 **게임의 선호 플레이 표가 있어야** 이 카드가 보입니다(없는 세이브는 카드 자체가 없음).
- 이름은 확정된 것(약 44개)은 게임의 영어 이름으로, 나머지는 `#번호`로 나올 수 있습니다.
- 다중수정에서 **Clear all preferred moves**나 선호 플레이 추가·삭제로 한꺼번에 바꿀 수 있습니다([다중수정](04_bulk_edit.md)).

## 5. 활용 예시
| 하고 싶은 일 | 방법 |
|---|---|
| **윙어를 센터포워드로 기용** | 포지션 맵의 ST 점을 눌러 Natural까지, 또는 Position Ratings에서 Striker를 20으로 |
| **풀백이 윙백도 소화하게** | Left/Right wing-back을 Accomplished 수준(15 안팎)으로 |
| **골키퍼는 GK만** | GK를 20, 필드 포지션은 낮게 |
| **양발잡이 만들기** | Left foot·Right foot 모두 18 이상 |
| **돌파형 윙어 만들기** | Preferred Moves에서 `Cuts Inside`, `Runs With Ball Down Left/Right` 켜기 |

## 6. 알아 두기
- 포지션 숙련도는 선수의 **능력치(CA)를 바꾸지 않습니다.** 어느 자리에서 얼마나 능숙한지만 정합니다.
- 주 포지션이 하나도 없으면 게임이 어색하게 동작할 수 있으니 하나 이상은 Natural로 두세요.
- 필드 포지션의 정확한 이름·약어는 UI 언어에 따라 표시됩니다. 위 그림은 영어 UI입니다.
