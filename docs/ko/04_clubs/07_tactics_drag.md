# 구단 Tactics 탭: 대형 · 형태 · 수비 · 공격 (피치 끌기 포함)

> **접근 경로**: **Club (구단)** › 구단 선택 › **Tactics** 탭 › 하위 탭 `Formation / Shape / Defending / Attacking / Set pieces / Captain`  
> **지원 버전**: FMM26 / FMM27  
> 세트피스·주장은 [다음 문서](08_set_pieces_captains.md)에서 설명합니다.

## 0. 누가 무엇을 고칠 수 있나
| 구분 | 내 구단 | 다른 구단(AI) |
|---|---|---|
| 포메이션 선택 | 가능 | 가능 |
| 포지션 끌어서 옮기기 | **가능** | 불가("포지션 끌기 이동은 내 구단 전술에서만 지원합니다") |
| 역할 · 방어(마킹) | 가능 | 가능(저장된 역할 값, 자리에 맞지 않으면 게임 방식으로 계산해 보여 줌) |
| 팀 지시(형태·수비·공격) · 전술 템플릿 | 가능 | **보기만**(세이브에 저장되지 않는 계산값을 게임과 같은 식으로 보여 줌) |
| 골키퍼 볼 배급 | 가능 | 보기만 |
| 세트피스 | 가능 | 불가 |
| 주장 순번 | 가능 | 가능 |

## 1. Formation (대형)
![Formation 하위 탭](../../images/04_clubs/pc_club_tactics_form.png)

- **왼쪽**: 경기장 위에 선수 포지션 점이 있고, 점 안에 **역할 약어**가 표시됩니다(역할이 정해지지 않으면 포지션 코드). 노랗게 선택된 점이 오른쪽 패널의 대상입니다.
- **오른쪽 `INSTRUCTIONS: MC`**(선택한 포지션): `Tactical role` 칩(예: Central midfielder · Deep-lying playmaker · Anchor · Ball-winning Midfielder · Box-to-box Midfielder · Advanced Playmaker · Roaming Playmaker). 역할을 고르지 않으면 "No role set. The game chooses automatically."
- 역할을 고르면 점 안 약어가 바뀌고(그림: `BWM`), 아래에 **Marking**(`Zonal / Player`), 주요 능력치 안내(예: Tackling / Positioning / Aerial / Strength / Decisions), **Recommended XI**(그 자리에 맞는 선발 추천 선수 2명)가 나옵니다.
![역할 선택](../../images/04_clubs/pc_club_tactics_role.png)
- 경기장 아래에서 **포메이션(대형)**을 고릅니다. 21종 중 선택하며 바꾸면 포지션 점이 새 형태로 재배치됩니다.

### 포지션 끌어서 옮기기 (내 구단만)
피치의 선수 칩을 손가락/마우스로 **끌어서** 5개 구역 어디든 옮길 수 있습니다.
- 구역: 5열 × 6행(+ SW 1칸). 1선 `FL · ST · FR`(좌 윙 · 중앙 3칸 · 우 윙), 2선 `AML · AMC · AMR`, 중원 `ML · MC · MR`, 수비형 `DML · DMC · DMR`, 수비 `DL · DC · DR`, 스위퍼 `SW`(중앙 1칸).
- 중앙 1~3명은 **자동 간격**으로 재배치됩니다.
- 칩 근처를 누르면 화면 스크롤 대신 드래그가 되고, 빈 잔디를 누르면 스크롤이 유지됩니다.
- 안내: `선수를 끌어서 5칸 어디든 옮길 수 있습니다 (좌·우 윙, 중앙 3칸 자동 간격).`
- 1선 좌·우(`FL`·`FR`)는 역할 목록이 ST와 다릅니다(인사이드 포워드 · 전진형 포워드 · 프레싱 포워드). 선발 추천도 FL→ST/AML, FR→ST/AMR 자리 선수로 맞춥니다.
- **확인 수준**: PC 검증, 게임 검증 전.

## 2. Shape (형태)
![Shape 하위 탭](../../images/04_clubs/pc_club_tactics_shape.png)

- 맨 위 **TACTICAL STYLE**: 전술 템플릿 13종 칩 — Tiki-Taka · Vertical Tiki-Taka · Control Possession · Gegenpress · Wing Play · Basic · Route One · Fluid Counter-Attack · Direct Counter-Attack · Catenaccio · Low Block · Mid Block · Counter Press. 현재 값과 같은 칩은 강조됩니다. 안내: "Applying a style sets team instructions and goalkeeper distribution. Formation and roles stay as they are." — **템플릿은 팀 지시와 골키퍼 배급만 바꾸고, 포메이션·역할은 그대로** 둡니다(내 구단만).
- **TEAM INSTRUCTIONS › SHAPE**: **Mentality**(`Contain · Defensive · Counter · Balanced · Control · Attacking · Overload`), **Width** 등. 선택에 따라 왼쪽 경기장 그림이 바뀝니다(폭 = 선수 간격, 성향 = 측면 전진 화살표).

## 3. Defending (수비)
![Defending 하위 탭](../../images/04_clubs/pc_club_tactics_def.png)

| 팀 지시 | 선택지 |
|---|---|
| **Defensive line** | Deep / Balanced / High |
| **Closing down** | Sit back / Own half / All over |
| **Tackling** | Cautious / Normal / Devoted |
| **Offside trap** | No / Yes |
| **Time wasting** | No / Yes |

왼쪽 그림이 바뀝니다: 라인 높이 · 압박 범위(갈매기) · 태클(공 테두리) · 오프사이드(깃발) · 시간 끌기(시계).

## 4. Attacking (공격)
![Attacking 하위 탭](../../images/04_clubs/pc_club_tactics_att.png)

| 팀 지시 | 선택지 |
|---|---|
| **Final third (crossing)** | Early crosses / Look for overlap |
| **Final third (finishing)** | Shoot on sight / Work into box |
| **Final third (breaking through)** | Run at defence / Through balls |
| **Passing style** | Short / Mixed / Direct / Long |
| **Passing focus** | Left / Centre / Right / Both flanks / Mixed |
| **Goalkeeper distribution** | 공격 하위 탭 하단 |

왼쪽 그림: 패스 집중 · 유형(노란 화살표 방향·길이) · 골키퍼 배급(주황 화살표).

## 5. 팀 지시는 어떻게 저장되나
- 멘탈리티 · 패스 스타일 · 압박 같은 항목은 **서로 배타적인 그룹**이라 그룹 안에서 하나만 켜집니다.
- 선수 개별 지시는 게임 화면에서 바꾸는 항목이 **골키퍼 배급뿐**이라 그것만 편집합니다.
- 슬롯별 역할·방어 바이트의 의미 일부는 가설이며 게임 확인 전입니다.
- 저장된 전술 슬롯(여러 전술 저장)은 해독하지 못해 지원하지 않습니다.
- AI 구단의 팀 지시 표시는 게임 계산식을 이식한 값입니다(원본 기계어와 대조 일치, 선수단 전력 입력은 대조하지 않음).

## 6. 활용 예시
| 하고 싶은 일 | 방법 |
|---|---|
| **게겐프레스 전술로 변경** | Shape › TACTICAL STYLE `Gegenpress` |
| 수비형 미드필더를 앵커로 | Formation › 해당 점 선택 › `Anchor` |
| **윙어를 ST 자리로 끌어 옮기기** | 칩을 끌어 중앙 칸에 놓기 |
| 수비 라인을 높게 | Defending › Defensive line `High` + Offside trap `Yes` |
| 모든 AI 구단 포메이션 통일 | [구단 다중수정](01_search_filter_bulk.md) 포메이션 항목 |
| 전술 변경만 취소 | 전술 초기화(전술 변경만 되돌림) 또는 상단 **Reset** |

## 7. 확인 수준
조회·편집은 PC 검증입니다(구조는 REA 기반 해독을 이식). 게임에서 전술 효과·AI 반응은 검증하지 않았습니다.
