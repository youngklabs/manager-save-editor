# 심판 (Referees)

> **접근 경로**: **Staff (스탭)** 목록에서 `Role = Referee` 행 선택 (필터 `Role` 포함 `Referee` 또는 이름 검색)  
> **지원 버전**: FMM27

## 1. 심판도 스탭 목록에 있습니다
심판은 별도 메뉴가 아니라 **스탭 목록의 한 역할**입니다. 이름·나이·국적이 보이고 Club·Club job은 항상 `Free agent`(무소속)입니다. 상세는 일반 스탭과 같은 틀(머리 + `Attributes | Personal | Contract | Relations` 탭)로 열립니다.

![심판 Attributes 탭](../../images/03_staff/pc_staff_referee_role.png)

머리는 중립 색 띠이고 `[Referee]` 칩과 **CA · PA 상자**가 있습니다(예: Daniel Richardson, CA 80 / PA 80).

## 2. Attributes 탭의 카드
| 카드 | 항목 | 입력 |
|---|---|---|
| **ABILITY (CA · PA · REPUTATION)** | Current ability (CA) · Potential ability (PA) · Reputation (0–10,000) | `[− 80 +]`, 평판은 0~10,000 |
| **ATTRIBUTES (1–20)** | Allowing Flow · Discipline · Important Matches · Pressure · Refereeing · Running The Line | 각 1~20 |
| **PERSONALITY** | 성격 8종 | 각 1~20 (감독·코치와 같은 항목) |
| **INTERNATIONAL · GRADE** | 국제 심판 표시(추정) · 등급(추정) | 예/아니오 · 코드 6종 |
| **COMPETITIONS OFFICIATED** | 담당 대회 | **읽기 전용** 목록(그림: Novira 컵 남부) |

- 심판의 **CA·PA·평판은 감독의 CA·PA·평판과 별개 값**입니다. 평판 범위도 심판은 0~10,000입니다.
- 능력치 6종의 이름은 게임 문구에 근거한 번역이며 일부는 추정입니다. 국제 심판 표시와 등급의 정확한 의미는 확정하지 못해 표에 `(추정)`이 붙습니다.
- 심판의 **담당 대회**는 보기만 하고 바꿀 수 없습니다.

## 3. 다른 탭
| 탭 | 내용 |
|---|---|
| **Personal** | 이름·생년월일·국적 편집. 평판 카드는 없음(평판은 위 Attributes 카드) |
| **Contract** | 계약이 없어 `Free agent`, 날짜 `-`, "Referees have no contract." |
| **Relations** | 선수와 같은 4카드. 심판도 좋아하는/싫어하는 구단·인물을 가질 수 있음 |

심판은 [역할 카드](04_profile_and_roles.md)에 `Referee` 한 줄만 나오며, 다른 역할로 바꾸거나 다른 역할을 추가할 수 없습니다.

## 4. 활용 예시
| 하고 싶은 일 | 방법 |
|---|---|
| **엄격한 심판**을 만들기 | Discipline을 높이고 Allowing Flow를 낮춤(AI 판정 성향. 효과는 게임에서 확인하지 않음) |
| 평판이 낮은 심판이 **큰 경기**를 보게 | Important Matches, Pressure를 올림 |
| 심판 전원을 일괄 수정 | 필터 `Role` 포함 `Referee` → [다중수정](02_bulk_edit.md)(CA·PA·평판·능력치 6종·국제 심판·등급 지원) |
| 특정 국가의 심판만 보기 | 필터 `Role` 포함 `Referee` + `Nationality` 같음 `원하는 나라` |

## 5. 내부 구조 (참고)
심판 레코드는 선수·일반 스탭 레코드와 **분리된 별도 표**에 있어 서로 덮어쓰지 않습니다. 심판 번호는 선수 · 스탭 번호와 다른 값이며, 심판 목록 이름은 추정 연결이 섞여 있습니다.

## 6. 확인 수준
조회와 편집은 PC 검증입니다(심판 CA·국제 심판 표시·성격을 편집 → 저장 → 재열기로 대조). 게임에서 판정 성향이 어떻게 달라지는지는 확인하지 않았습니다.
