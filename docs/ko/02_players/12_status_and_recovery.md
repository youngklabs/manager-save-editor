# Status 탭: 컨디션 · 사기 · 부상 · 불만 · 정지 · 은퇴 · 관심 구단 · 빠른 정리

> **접근 경로**: **Players (선수)** › 선수 선택 › **Status** 탭  
> **지원 버전**: FMM27 (상태 정보를 읽지 못하는 세이브는 카드마다 "이 세이브에서는 정보를 찾지 못했습니다" 안내)

## 1. 이 탭으로 할 수 있는 것
선수의 **몸 상태와 정신 상태**를 한 화면에서 보고 고칩니다.

- 컨디션 · 피로 · 사기 편집
- 부상 추가 / 해소 / 남은 일수 편집
- 불만 추가 / 해소
- 출장 정지와 경고 누적 편집
- 은퇴 발표 만들기 / 취소 / 날짜 변경
- 이 선수에게 관심을 보이는 구단 편집
- **Quick reset**: 컨디션·부상, 사기·불만·정지를 한 번에 정리

![Status 탭](../../images/02_players/pc_status.png)

3열 구성입니다: **1열 CONDITION & MORALE + INJURY / 2열 COMPLAINTS + SUSPENSIONS · BOOKINGS + INTERESTED CLUBS / 3열 RETIRING + QUICK RESET**. 모든 카드는 없어도 `None` 또는 안내 + 추가 버튼으로 항상 표시됩니다.

## 2. CONDITION & MORALE
| 항목 | 편집 | 설명 |
|---|---|---|
| **Condition** | 읽기 | 체력 %(컨디션 합성값) |
| **Game status text** | 읽기 | 게임이 표시하는 상태 문구(Match Fit · Lacking Match Practice · Unfit 등). 값에 따라 자동 계산 |
| **Condition 1 % / Condition 2 %** | 편집 | 컨디션의 저장 값 두 개 |
| **Fatigue (−1500 to 1500)** | 편집 | 피로도 |
| **Morale (1–20)** | 편집 | 사기 |

**예시**: 부진한 선수를 쓰고 싶을 때 Condition 1·2를 100으로, Fatigue를 0 근처로 → Game status text가 `Match Fit`으로 바뀝니다. 사기는 20이 최고입니다.

> 게임 안에서 사기 상세는 별도 계산이 있어, 여기서 올려도 게임이 다시 조정할 수 있습니다.

## 3. INJURY (부상)
- **없음**일 때: `Injury  None` + **Add injury**(부상 추가) 버튼. → [부상 추가 팝업](13_injury_unhappy_discipline.md)
- **부상 중**일 때 카드가 아래 행으로 바뀝니다.

![부상 중인 선수](../../images/02_players/pc_status_injured.png)

| 행 | 설명 |
|---|---|
| **Injury type** | 부상 종류(예: damaged shoulder, sprained ankle). 약 83종. 이름표는 추정 |
| **Body part** | 부위 |
| **Start date** | 시작일 |
| **Total days out** | 총 결장일(예: 27 day(s)) |
| **Days remaining** | **편집 가능**. `[− N +]` — 저장 때 총 결장일 = 경과일 + N 으로 다시 계산됩니다(범위 1~2000) |
| **Stage** | 진행 단계(재활 중 등). 남은 일수로 자동 계산 |
| **Same-type count** | 같은 종류 부상 횟수 |
| **Clear injury** | 부상 해소 |

- "재활 중에는 체력이 최대 90%로 제한됩니다" 안내가 붙고, 이때 `Game status text`가 "Unfit" 등으로 나타납니다.
- 과거 부상이 있을 때만 "최근 부상 종류" 행이 추가로 보입니다.
- **부상 중 CA 하락**은 의미를 확정하지 못해 표시·편집하지 않습니다.

## 4. COMPLAINTS (불만)
- 불만이 없으면 `Complaint flags  None`과 **Add complaint** 버튼.
- 불만이 있으면 **불만 항목별 이름 행**(예: "Mindful of media/fans  On  [Cleared]")이 나타납니다. 이름이 있는 항목은 행마다 **Cleared(해소)** 버튼이 있고, 이름이 아직 해독되지 않은 항목은 `Complaint bit #번호  On (read-only)`로 읽기 전용입니다.
- 아래 **Clear complaints**(모두 해소)와 **Add complaint**가 있습니다. 계약이 없는 선수는 **Add complaint**가 비활성입니다.
- 이름은 게임 문구에 기반한 설명이며(43종), 일부는 추정이 섞여 있습니다.

![불만이 있는 선수](../../images/02_players/pc_status_unhappy.png)

## 5. SUSPENSIONS · BOOKINGS (출장 정지·경고)
- 정지·경고가 없으면 `None` + **Add booking** / **Add suspension** 버튼.
- 정지가 있으면 줄마다 `대회 이름  [− 남은 경기 +]  Delete`, 날짜 방식 정지는 "날짜까지 정지"(읽기 전용, 삭제만). 경고 누적은 `대회 이름  [− 카드 수 +] 장`.
- 대회 이름은 정지 항목 자체의 범위로 붙입니다(`UEFA Super Cup`, `France domestic competitions`, `European competitions`, 종류를 모르면 `Other competitions`).
- **Add suspension / Add booking**은 팝업으로 대회와 경기 수(카드 수)를 고르는 방식입니다. → [정지·경고 추가 팝업](13_injury_unhappy_discipline.md)

## 6. INTERESTED CLUBS (관심 구단)
이 선수에게 관심을 보이는 구단을 최대 6곳 편집합니다(**Add club** / 줄마다 삭제 / **Clear all**). AI 구단이 이 선수를 영입하려는 경향에 영향을 주는 정보입니다. 값 캐시 표를 읽지 못한 세이브는 `None` 한 줄만 보입니다.

## 7. RETIRING (은퇴)
| 상태 | 화면 |
|---|---|
| **No retirement schedule** | **Create retirement announcement** 버튼 — 은퇴 발표를 만들어 은퇴 일정을 시작 |
| **Retirement planned (not announced)** | **Announcement date / Retirement date** 달력, **Announce now**(지금 발표), **Cancel retirement**(은퇴 취소) |

![은퇴 예정 선수](../../images/02_players/pc_status_retiring.png)

- 안내: "Whether the player actually retires on that date is up to the game." — 은퇴일이 되면 **실제로 은퇴할지는 게임이 정합니다.**
- 은퇴 취소 후 발표일·은퇴일 변경, 무소속 은퇴 잔여 처리는 주 단위 진행에서 확인이 필요한 부분이 남아 있습니다.

## 8. QUICK RESET (빠른 정리)
| 버튼 | 하는 일 |
|---|---|
| **Peak condition — Apply** | 컨디션 1·2를 100, 피로도를 0으로 맞추고 부상을 해소 |
| **Ideal environment — Apply** | 사기 20, 불만 해소, **경기 수 방식 출장 정지 해소**(남은 경기 편집은 먼저 되돌림) |
| **Restore values from before reset — Undo** | 이 정리로 바꾼 편집들의 변경 기록을 지움(저장 전) |

해당 값이 없는 세이브에서는 버튼이 비활성입니다.

## 9. 활용 예시
| 하고 싶은 일 | 방법 |
|---|---|
| **부상으로 빠진 에이스를 바로 복귀** | Injury › **Clear injury** (또는 Quick reset › Peak condition) |
| **회복 기간을 짧게만** | Days remaining을 3으로 |
| **불만 가득한 선수를 달래기** | Complaints › **Clear complaints**, 사기를 20으로 → 또는 Ideal environment Apply |
| **징계로 못 뛰는 선수 풀어주기** | Suspensions › Delete, 또는 Ideal environment |
| **노장 은퇴를 철회** | Retiring › **Cancel retirement** |
| **이 선수에게 이적 소문 만들기** | Interested clubs › **Add club** |
| **팀 전원을 완전 회복** | [선수 다중수정](04_bulk_edit.md)의 **Full recovery** 빠른 버튼 |

## 10. 확인 수준
| 기능 | 상태 |
|---|---|
| 부상 해소·추가 | **게임 검증 있음**(사용자 게임 확인) |
| 불만 추가(`Transfer wish` 등) | 비트 0 추가본의 게임 로드·표시 확인(폰). 다른 비트·삭제는 미검증 |
| 출장 정지 추가(슈퍼컵·리그 정지) | 폰에서 반영 확인(사용자 확인). 정지 삭제·소화는 로드 안전까지 |
| 경고 카드 수 | 게임 화면에 카드 수가 표시되지 않아 **검증 불가**(추가본 2개 로드 성공까지) |
| 컨디션·피로·사기, 은퇴, 관심 구단, 빠른 정리 | PC 검증 단계(일부 구현 확인) |
