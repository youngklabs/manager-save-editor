# 구단 Dynamics 탭: 멘토링 · 사회 집단 · 계층 · 관계(연계)

> **접근 경로**: **Club (구단)** › 구단 선택 › **Dynamics** 탭  
> **지원 버전**: FMM27 (**내 구단만**. 다른 구단은 안내문)

하위 탭 4개: **Mentoring / Social groups / Hierarchy / Relations**. 선수 사기·팀 분위기는 이 탭에서 표시·편집하지 않습니다(선수 Status 탭에서 편집).

> 세이브에 내 구단의 역학 구역이 없으면(구단을 옮긴 직후 등) Social groups · Hierarchy · Relations는 "아직 게임 내 역학 관계가 생성되지 않았습니다."만 보이고 Mentoring만 선수단 명단으로 그대로 쓸 수 있습니다. 또 게임이 화면 진입 때 이 값을 **다시 계산**하므로 편집이 유지되는지는 게임에서 확인해야 합니다.

## 1. Social groups (사회 집단)
![사회 집단](../../images/04_clubs/pc_club_dynamics_group.png)

네 칸에 선수 버튼이 들어 있습니다: **CORE GROUP(핵심) · SECONDARY GROUP(2차) · OTHER(기타) · NONE(해당 없음)**.
- 선수 버튼을 누르면 옮길 곳을 고릅니다. **Select several**을 켜면 여러 명을 체크한 뒤 `Move n here`로 한 번에 옮깁니다.

## 2. Hierarchy (계층)
![계층](../../images/04_clubs/pc_club_dynamics_rank.png)

세 줄: **TEAM LEADERS(팀 리더) · INFLUENTIAL PLAYERS(영향력 있는 선수) · OTHER(기타)**. 조작은 사회 집단과 같습니다.

## 3. Relations (연계)
![연계](../../images/04_clubs/pc_club_dynamics_link.png)

- 왼쪽 **PLAYER**: 선수 목록(연계 많은 순, 좋음/나쁨 수 표시). All로 전체.
- 오른쪽 **LINKS (n)**: 연계 한 줄 = 두 선수 · 막대 · `[−] 점수 [+]` · 등급(`Very good · Good …`) · ✕(삭제). 점수 **−100~100**.
- **Add link**(연계 추가), **Make shown links good or better**(보이는 연계 모두 `Good` 이상으로), **Undo**.

## 4. Mentoring (멘토링)
![멘토링](../../images/04_clubs/pc_club_dynamics_mentor.png)

- **MENTORING PARTNERSHIPS (n)**: 멘토 · 후배(**23세 이하**) · 진척(0~100) · 기간(주). 없으면 `No mentoring partnerships.`과 **Add mentoring**.
- 멘토나 후배를 바꾸면 **진척이 0부터** 다시 시작됩니다. 기존 짝의 진척 · 주 수를 고치거나 삭제하고, 되돌리기가 있습니다.
- 새로 만든 짝 레코드는 게임이 만든 레코드와 바이트 단위로 같은 구조입니다(PC 대조).

## 5. 활용 예시
| 하고 싶은 일 | 방법 |
|---|---|
| **주전급 선수를 핵심 그룹으로** | Social groups에서 선수 선택 → Core group으로 이동 |
| 라커룸 분위기 갈등 선수 간 연계 개선 | Relations › 연계 점수 `+`, 또는 `Make shown links good or better` |
| **유망주에게 베테랑 멘토** | Mentoring › Add mentoring › 멘토·후배 선택 |
| 팀 리더 지정 | Hierarchy › Team leaders로 이동 |

## 6. 확인 수준
PC 검증입니다(구조는 REA 기반). 게임이 편집 내용을 그대로 유지하는지는 확인하지 않았습니다.
