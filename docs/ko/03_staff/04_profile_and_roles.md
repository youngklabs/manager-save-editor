# 스탭 Personal 탭: 개인정보 · 평판 · 역할 추가/변경 · 선수 겸 스탭

> **접근 경로**: **Staff (스탭)** › 스탭 선택 › **Personal** 탭  
> **지원 버전**: FMM27 (역할 카드는 내부 검증을 통과한 세이브에서만 변경 단추 활성)

## 1. 화면 구성
선수의 Personal 탭과 **같은 화면**을 스탭 모드로 보여 줍니다([선수 Profile 문서](../02_players/08_profile_and_face.md) 참고). 스탭 모드에서 달라지는 점만 아래에 정리합니다.

![스탭 Personal 탭](../../images/03_staff/pc_staff_coach_profile.png)

| 카드 | 내용 |
|---|---|
| **PICTURE** | 사진. 그래픽 연동 전에는 `Graphics are not linked…` 안내와 Add / Edit / Delete 버튼 |
| **NAME** | Name · Surname · Common name(🔍 눌러 검색해 바꿈) · Display name · Person ID · UID |
| **BASIC INFO** | Date of birth(달력) · Age(자동) · Nationality · Ethnicity. **키·몸무게·등번호·선호 등번호는 없음** |
| **OTHER NATIONALITIES (n/3)** | 추가 국적 최대 3개 |
| **NATIONAL TEAM (PLAYING DAYS)** | 선수 시절의 Caps · Goals · U21 caps · U21 goals. 대표팀 소속·국가대표 은퇴 줄은 없음 |
| **REPUTATION (0–10,000)** | Home / Current(/ World) Reputation. **지도자 자질(감독 기록)이 있는 사람에게만** 표시 |
| **역할 카드** | 아래 §3 |

- **ID가 두 가지입니다.** Person ID(내부 인물 번호)와 UID(게임 전체 인물 값)는 서로 다른 값이며 서로 바꿔 쓰지 않습니다.
- 평판은 **감독의 Reputation**을 이 탭에서 고칩니다(능력 탭 하단에도 "평판은 개인정보 탭에서 고칩니다" 안내가 있음).

## 2. 선수 겸 스탭
선수이면서 동시에 스탭인 사람은 **선수 편집 데이터와 스탭 편집 데이터를 서로 분리**해 두 번호로 관리합니다. 한쪽을 고쳐도 다른 쪽 레코드를 덮어쓰지 않습니다.

- 목록에서 이런 사람은 Club job이 `Player-Coach` / `Player-Manager` / `Player-Assistant manager`로 나옵니다.
- 필터 `Also a player`(예/아니오)로 이런 사람만 찾을 수 있습니다.

## 3. 역할 카드 — 역할 추가 · 변환
기본 정보 카드 아래의 작은 카드에 **가진 역할 줄 · 구단 직무**와 변경 버튼이 나옵니다.

| 지금 상태 | 나오는 버튼 | 결과 |
|---|---|---|
| 감독만 | **Add coach** / **Change to medical staff** | 감독 + 코치 / 의료진으로 변환 |
| 감독·코치 | **Remove coach** / **Change to medical staff** | 코치 삭제(감독만 남음) / 변환 |
| 의료진 | **Change to manager** / **Change to manager + coach** | 변환 |
| 스카우트 | (다른 역할이 함께 있을 때만) **Remove scout** | 스카우트만이면 마지막 역할이라 삭제 단추 없음 |
| 위 모두 | **Add scout** | 스카우트 역할을 **추가**(다른 역할과 함께여도 가능) |

규칙과 제한:
- **마지막 하나 남은 역할은 지우는 단추가 없습니다.** 엔진도 거절합니다.
- 구단 직무 **칸에 현재 앉아 있으면** 변환·삭제 단추는 비활성이고 안내가 표시됩니다. 직책을 먼저 해제하세요(구단 › Transfer 탭).
- 스탭을 **선수로** 바꾸거나 **심판으로** 바꾸는 기능은 없습니다.
- 내부 사전 검증에 실패한 세이브는 단추 없이 "이 세이브에서는 스카우터를 추가·삭제할 수 없습니다" 안내만 표시됩니다.
- 현재 직책(구단 직무)은 읽기 전용입니다. 직책 변경은 [구단 › Transfer 탭](../04_clubs/06_squad_and_staff.md)의 스탭 이적으로 합니다.

**예시**
| 하고 싶은 일 | 방법 |
|---|---|
| 감독을 **코치로도 쓰기** | Personal › 역할 카드 **Add coach** |
| 쓰이지 않는 의료진을 **감독 후보로** | **Change to manager** (직책이 없을 때만) |
| 코치에게 **스카우트 눈**을 달아 주기 | **Add scout** |

## 4. 확인 수준
| 기능 | 상태 |
|---|---|
| 개인정보·평판 편집 | PC 검증 |
| 역할 변환(코치 추가·삭제, 의료진 ↔ 감독) | PC 검증 |
| 스카우트 추가 | 폰에서 **추가본이 게임에 로드**되고 스탭 프로필 역할에 "스카우트"가 표시되는 것까지 확인(코치 사례). **삭제는 미검증** |
