# Attributes 탭: CA·PA와 모든 능력치 편집

> **접근 경로**: **Players (선수)** › 선수 선택 › **Attributes** 탭 (상세의 첫 번째 탭)  
> **지원 버전**: FMM26 / FMM27

## 1. 이 탭으로 할 수 있는 것
선수의 **CA(현재 능력)·PA(잠재 능력)**, 기술·정신·신체·골키퍼 능력치, 히든 능력치, 성격 수치를 한 화면에서 **[−] [값] [+]** 로 고칩니다. 값을 직접 입력해도 됩니다. 고친 값은 **변경 목록에 쌓이고**, 화면 오른쪽 위 **Save**를 눌러야 세이브에 기록됩니다(**Reset**은 저장하지 않은 모든 변경을 되돌림).

![Attributes 탭](../../images/02_players/pc_ability_top.png)

맨 위 띠의 `* Attributes whose in-game value depends on CA` 는 "이 표시가 붙은 능력치는 **게임 화면 값이 CA에 따라 달라진다**"는 뜻입니다(어두운 배경 줄 + 값 옆 작은 `*`). 위 그림에서 Crossing·Dribbling·Passing 같은 줄입니다.

## 2. 카드별 설명

### 2-1. ABILITY (1–200)
| 항목 | 설명 |
|---|---|
| **Current ability (CA)** | 현재 능력. 1~200. 선수의 종합 수준을 결정하는 핵심 값입니다. |
| **Potential ability (PA)** | 잠재 능력. 1~200. 성장 한도로 쓰입니다. |

- 상단 머리 영역의 **CA/PA 상자**는 이 값과 같으며, 값을 고치면 즉시 갱신됩니다.
- **CA만 올리고 개별 능력치를 그대로 두면** 게임 안에서 능력치 합산이 어색해질 수 있습니다. 자연스럽게 키우려면 아래 [게임식 성장](07_engine_growth.md)을 쓰세요.
- **CA 수치를 직접 바꾸는 것과 "성장"은 다른 기능**입니다. 전자는 숫자만 바꾸고, 후자는 게임의 성장 규칙으로 능력치까지 함께 분배합니다.

### 2-2. ENGINE GROWTH
**CA +5 / CA +10 / CA +20 / Full potential** 네 버튼. 눌러 확인하면 게임식 성장이 한 번에 적용됩니다. 자세한 동작은 [게임식 성장](07_engine_growth.md).

### 2-3. PHYSICAL (신체)
Pace(속도) · Stamina(지구력) · Strength(몸싸움) · Agility(민첩성). 각 1~20.

### 2-4. TECHNICAL · MENTAL (기술·정신)
Heading · Jumping · Crossing · Dribbling · Passing · Shooting(골 결정력) · Long shots · Tackling · Technique · Creativity · Decisions · Movement(오프 더 볼) · Positioning · Aggression · Leadership · Unselfishness · Work rate 등 17개.

### 2-5. GOALKEEPER (골키퍼)
Aerial reach · Handling · Kicking · Reflexes · Communication · Throwing. 6개 모두 CA 의존(`*`) 능력치입니다. 필드 선수의 값은 낮고 골키퍼 선수는 높습니다.

![아래쪽: 신체·골키퍼·성격](../../images/02_players/pc_ability_bottom.png)

### 2-6. HIDDEN · OTHER (히든·기타)
Consistency(꾸준함) · Big matches(큰 경기) · Injury proneness(부상 경향) · Versatility(다재다능) · Flair · Set pieces · Penalties.

### 2-7. PERSONALITY (성격)
- 8개 수치: Adaptability · Ambition · Determination · Loyalty · Pressure · Professionalism · Sportsmanship · Temperament.
- **Game personality(게임 성격 분류)**: 위 수치로 게임이 계산하는 성격 이름(예: Demanding = 까다로움). 오른쪽 돋보기를 누르면 **61개 유형 중 하나를 고를 수 있습니다.** 고르면 에디터가 그 유형이 나오도록 **성격 수치(필요하면 분류에 쓰이는 능력치 5개)를 가장 적게 바꾸는 값**을 찾아 "Demanding: Ambition 18→20 …"처럼 **무엇이 바뀌는지 확인창**으로 보여 주고, **Apply**하면 변경 목록에 들어갑니다. 만들 수 없는 유형이면 안내창이 뜹니다. (게임 안 편집기가 같은 방식으로 동작하는지는 확인하지 못했습니다.)

## 3. 편집 방법
- **[−] [+]**: 1씩 증감. 값 칸에 **직접 입력**해도 됩니다.
- 허용 범위는 능력치 1~20, CA/PA 1~200입니다.
- 설정에서 **능력치 표시 방식**(내부값 / 1~20)을 바꾸면 일부 칸(예: 커뮤니케이션)의 표기가 따라 바뀝니다.
- 능력치를 바꾸면 위 머리 영역의 **요약 3열·레이팅이 즉시 다시 계산**됩니다. 별도 "게임 표시값" 입력칸은 없습니다. 세이브에 저장된 값만 고치고, 표시값은 자동 계산됩니다.
- 한 능력치를 고쳐도 **다른 능력치를 자동으로 바꾸지 않습니다.**

## 4. 활용 예시
| 하고 싶은 일 | 방법 |
|---|---|
| 특정 능력치만 올려 **슈터 만들기** | Shooting·Composure 계열을 20으로. CA는 따로 맞추거나 놔둠 |
| **유망주 PA 늘리기** | PA를 190으로 올리고, 성장 버튼으로 CA도 따라 올림 |
| **골키퍼를 필드 선수로** | GK 능력치를 낮추고 필드 능력치를 올린 뒤, Positions 탭에서 포지션 숙련도 조정 ([포지션](09_position_and_ppm.md)) |
| **까다로운 성격을 프로형으로** | Game personality 돋보기 → 원하는 유형 선택 → 확인창의 변경 내용 확인 후 Apply |

## 5. 확인 수준
| 항목 | 상태 |
|---|---|
| CA·PA 편집, 능력치 편집·표시값 계산 | **게임 검증 있음**(수정한 세이브를 게임에서 읽어 표시값 대조) |
| 성격 8수치·분류 문구 | **게임 검증 있음**(문구 11명 일치) |
| 성격 유형 선택(역해) | PC 검증만. 게임 안 편집기와의 일치는 미확인 |
| 엔진 성장 버튼 | PC 검증(게임 로드·화면 2명 일치). 피지컬은 근사 |
