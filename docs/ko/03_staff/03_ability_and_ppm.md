# 스탭 Attributes 탭: 역할별 능력 · 성격 · 코치 선호 플레이

> **접근 경로**: **Staff (스탭)** › 스탭 선택 › **Attributes** 탭 (첫 번째 탭)  
> **지원 버전**: FMM26 / FMM27

## 1. 먼저 알아 둘 것 — 역할마다 카드가 다릅니다
스탭 한 명은 감독·코치·스카우트·의료진 중 하나 이상의 **역할 기록**을 가집니다. Attributes 탭은 **그 사람이 가진 역할에 맞는 카드**를 보여 주고, 오른쪽의 **PERSONALITY(성격)** 카드는 모든 스탭에게 공통입니다.

| 역할 | 왼쪽 카드 | 편집 항목 |
|---|---|---|
| Manager (감독) | MANAGER ABILITY RECORD | CA · PA · Formation |
| Coach (코치) | COACH ROLE | Specialism · Aptitude(읽기) · Badge |
| Scout (스카우트) | SCOUT ROLE | Specialism · Aptitude · Badge |
| Medical staff (의료진) | MEDICAL STAFF ROLE | Specialism · Aptitude · Badge |
| Referee (심판) | 심판 능력 3카드 | 아래 [§6](#6-심판-attributes) 참고 |

감독·코치 겸임자는 카드 위쪽에 **`Manager` / `Coach` 전환 버튼**이 나타나 역할별 기록을 오가며 편집합니다.

## 2. 감독 — MANAGER ABILITY RECORD
![감독·코치 겸임: 감독 기록](../../images/03_staff/pc_staff_coach_role.png)

| 항목 | 입력 | 설명 |
|---|---|---|
| **Current ability (CA)** | `[− 132 +]` | 감독의 현재 능력. 위 그림: 132 |
| **Potential ability (PA)** | `[− 145 +]` | 잠재 능력 |
| **Formation** | 드롭다운 | 선호 대형(`4-2-3-1`, `3-4-3` 등 12종). AI 감독이 선호하는 전술 틀에 영향 |

- 이 CA·PA는 **감독의 지도 능력치**입니다. 선수 CA와 이름이 같을 뿐 전혀 다른 값입니다.
- 내 감독(사용자 본인)은 머리 띠가 흰색 계열이고 `Manager (you) · National team Manager` 칩이 붙으며, 감독 카드만 나옵니다.

![내 감독의 Attributes 탭](../../images/03_staff/pc_staff_manager_role.png)

**예시**
| 하고 싶은 일 | 방법 |
|---|---|
| 내 감독을 **최고 감독**으로 | CA 190 이상, PA 200 (위 그림 MSE 27은 CA 140 / PA 200) |
| AI 감독에게 **공격적인 4-3-3**을 쓰게 | Formation을 `4-3-3`으로 |

## 3. 코치 — COACH ROLE
코치 역할이 있으면 `Coach` 버튼을 눌러 전환합니다.

| 항목 | 입력 | 설명 |
|---|---|---|
| **Specialism** | 드롭다운 | 전문 분야 7종(예: Goalkeeper · Defending …). 코치의 담당 훈련 분야 |
| **Aptitude** | 읽기 전용 | **PA에 따라 자동 계산**되는 적성(`Natural` 등). 직접 고치지 못함 |
| **Badge** | 드롭다운 | Bronze · Silver · Gold |

- 하단 안내: **평판(Reputation)은 Personal 탭에서 고칩니다.**

### 코치 선호 플레이 (Trainable preferred moves)
코치 카드 아래에 **이 코치가 선수에게 가르칠 수 있는 선호 플레이 칩**이 읽기 전용으로 표시됩니다.

- **세이브에 저장된 값이 아니라 게임이 시작할 때 계산하는 파생값**입니다. 입력은 세 가지입니다: 코치의 기록 번호(난수 씨앗), **Specialism**, **Badge**. 전문이 후보 목록을 정하고, 배지(브론즈 1 · 실버 2 · 골드 3)가 **개수**를, 기록 번호가 **어느 것을 뽑을지**를 정합니다.
- 칩은 눌러도 바뀌지 않습니다. 대신 **Specialism이나 Badge를 바꾸면 그 자리에서 칩이 다시 계산**됩니다(저장 전 편집 값 기준).
- 결과가 없으면 `None`. 칩 이름은 선수 선호 플레이와 같은 이름을 씁니다.
- 스카우트·의료진·감독만 있는 사람에게는 이 카드가 없습니다.
- **확인 수준**: 계산식은 폰 화면의 PSG 코치 4명(전문 2·4·6·7, 모두 골드)과만 대조했습니다. 브론즈·실버와 나머지 전문은 코드 계산만 있고 게임 대조는 아직 없습니다.

**예시**
| 하고 싶은 일 | 방법 |
|---|---|
| 특정 선호 플레이를 가르칠 코치 찾기 | 목록 필터 `Trainable preferred moves` 포함 `원하는 플레이`([스탭 필터](01_search_filter.md)) |
| 골드 배지로 **가르칠 수 있는 플레이 수 늘리기** | Badge를 `Gold`로 → 칩이 다시 계산(골드=3개) |

## 4. 스카우트 / 의료진
같은 자리에 역할 카드가 나옵니다.

![스카우트 역할](../../images/03_staff/pc_staff_scout_role.png)

| 카드 | Specialism 선택지 | Aptitude | Badge |
|---|---|---|---|
| **SCOUT ROLE** | 4종(그림: `Tactical analyst`, 대표팀 스카우트는 `First-team scout` 등) | 선택(그림: `Natural`) | Bronze / Silver / Gold |
| **MEDICAL STAFF ROLE** | 2종(그림: `Rehabilitation`) | 선택 | 동일 |

![의료진 역할](../../images/03_staff/pc_staff_medical_role.png)

- 스카우트·의료진의 **Aptitude는 직접 선택**할 수 있습니다(코치만 PA로 자동 계산).
- 스카우트 능력의 구체적 의미는 게임 내부 표만 해독이 끝난 부분이라 수치로 환산하지 않습니다.

## 5. PERSONALITY (성격) — 모든 스탭 공통
| 항목 | 범위 |
|---|---|
| Adaptability · Ambition · Determination · Loyalty · Pressure · Professionalism · Sportsmanship · Temperament | 각 **1~20** |

- 감독·코치·스카우트·의료진·심판 누구나 같은 8종입니다. 목록 필터·다중수정에도 같은 항목이 있습니다.
- 예) 충성심(Loyalty) 19인 감독은 구단을 떠나려 하지 않는 성향(위 그림 Juanjo Valencia). 야망(Ambition)·결단력을 올리면 더 높은 구단에 대한 욕구에 영향을 줍니다(효과 크기는 게임에서 확인하지 않음).

## 6. 심판 Attributes
심판은 같은 탭 틀 안에서 세 카드가 나옵니다. 자세한 설명은 [심판](06_referees.md).

## 7. 확인 수준
| 기능 | 상태 |
|---|---|
| 감독 CA·PA·Formation, 성격 편집 | PC 검증 |
| 코치 Specialism·Badge, 스카우트·의료진 편집 | PC 검증 |
| 코치 선호 플레이 칩 | PC 검증, 폰 화면 4명 대조(골드만) |
