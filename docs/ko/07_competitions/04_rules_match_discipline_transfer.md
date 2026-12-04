# 대회 Rules 탭 ①: 경기·형식 · 징계 · 이적·등록창

> **접근 경로**: **Competition (대회)** › 대회 선택 › **Rules** 탭 › 위쪽 5개 하위 탭 중 앞의 셋  
> **지원 버전**: FMM27 (일부 대회는 규칙 항목이 없어 해당 카드에 안내 문구만 나옵니다)

## 0. 먼저 알아 둘 것
Rules 탭 안에는 하위 탭이 5개 있습니다: **Match & format · Discipline · Transfer & reg. windows · Foreign & squad · Permit, contract & FFP**. 이 문서는 앞의 셋, 나머지 둘은 [규칙 ②](05_rules_foreign_loan_visa.md)입니다.

- 초록 안내 띠 `National rules shared across all Men competitions in <국가>.`가 있는 카드는 **그 나라 남자 대회 전체가 공유하는 국가 규칙**입니다. 한 대회에서 고쳐도 같은 나라의 다른 대회에 똑같이 적용됩니다. 여기서 고친 값은 [국가 › Rules](../06_nations/02_nation_rules_sync.md)와도 같은 값입니다.
- 모든 값은 **저장(Save)** 해야 반영되고, 아직 **게임 로드 검증이 끝나지 않은 항목이 많습니다**(아래 표 참고).

## 1. Match & format (경기·형식)
![Match & format](../../images/07_competitions/pc_comp_rules_match.png)

| 카드 | 항목 | 편집 | 설명 · 예시 |
|---|---|---|---|
| **POINTS RULES** | Points for a win / draw | `[− 3 +]` · `[− 1 +]` (0~10) | 승리·무승부 승점. 이 대회의 모든 규칙 변형과 진행 중인 시즌 사본에 **같은 값**을 씁니다. 예: 승점제를 옛날식으로 `2 / 1` |
| **VIDEO ASSISTANT REFEREE (VAR)** | VAR | **Enabled / Disabled** 선택 | 비디오 판독 사용 여부 |
| **SUBSTITUTION RULES** | Substitutions | 규정 선택 | 예 `5 from 9 subs (max 3…`처럼 **벤치 인원 · 교체 가능 수 · 교체 기회 제한**이 한 묶음으로 된 규정을 고름(화면에서 문구가 잘려 끝부분은 확인하지 못함) |
| **COMPETITION FORMAT** | Competition format · Teams · Rounds | **읽기** | `League · 20 teams · 2 rounds`(홈·원정 2바퀴). 형식 자체는 바꿀 수 없음 |
| 연장 · 승부차기 규정 카드 | 무승부 시 진행 | 토글 | 연장전 · 승부차기 · 원정 다득점. 리그에는 해당 값이 없어 **위 그림(리그)에는 나오지 않고** 컵 형식 대회에서 나타납니다(카드 영어 제목은 이 문서에서 직접 확인하지 못함) |

**예시**
| 하고 싶은 일 | 방법 |
|---|---|
| 리그를 **승점 승리 2점**으로 | Points for a win `2` → Save |
| 한 리그만 VAR 끄기 | VAR **Disabled** (여러 대회는 [대회 다중수정](01_comp_search_info_bulk.md)) |
| 컵 대회를 **무승부 없이** | 연장전·승부차기를 켬 |

## 2. Discipline (징계)
![Discipline](../../images/07_competitions/pc_comp_rules_disc.png)

두 카드로 구성됩니다.

### 2-1. COMPETITION DISCIPLINE SETTINGS — 이 대회가 어떤 징계 규칙을 쓰나
**Active discipline rule** 칸에서 이 대회에 **적용할 징계 규칙 묶음**을 고릅니다(그림: `League`). 🔍를 눌러 목록에서 선택합니다. 한 규칙 묶음을 여러 대회가 공유하므로, 고르는 순간 그 묶음의 정지 경기 수가 이 대회에 적용됩니다.

### 2-2. NATIONAL DISCIPLINARY RULES — 규칙 묶음별 정지 경기 수
국가 규칙이라 같은 나라 모든 대회가 공유하며, 현재 쓰이는 묶음에는 **`Active in this competition`** 이 붙습니다.

| 묶음(그림 예) | 항목 | 값 |
|---|---|---|
| **League · Active in this competition** | Yellow card ban at **5 / 10 / 15** cards (matches) | 1 / 2 / 3경기 |
| 〃 | Direct red card suspension (matches) | 1경기 |
| Disciplinary rules 2 / 3 | 위와 같은 4항목 | 대체 묶음 |
| **EFL Trophy** | Yellow card ban at **2 / 4** cards · 직접 퇴장 | 1 / 2경기 · 1경기 |
| **League Cup (Carabao Cup)** | Yellow card suspension · 직접 퇴장 | 각 1경기 |
| **FA Cup / FA Trophy** | Yellow card suspension · 직접 퇴장 | 각 1경기 |

**예시**
| 하고 싶은 일 | 방법 |
|---|---|
| **경고 누적 정지를 더 엄격하게** | League 묶음의 5카드 정지 `1 → 2` |
| 퇴장 징계를 3경기로 | Direct red card suspension `3` |
| 컵 대회에서 경고 1장 정지 없애기 | 해당 컵 묶음의 Yellow card suspension `0` |

**확인 수준**: 프리미어 리그의 기본값(5/10/15장 · 1/2/3경기)은 게임 규칙 화면과 일치하는 것을 확인했습니다. **수정한 값이 게임 경기에서 실제 정지로 이어지는지는 게임 검증 전**입니다.

## 3. Transfer & reg. windows (이적·등록창)
![Transfer & reg. windows](../../images/07_competitions/pc_comp_rules_win.png)

세 카드가 있고, **디비전 등급(Tier)별로 줄이 나뉩니다.**

| 카드 | 줄 이름 예 | 항목 |
|---|---|---|
| **TRANSFER WINDOWS** | `Summer Transfer windows · Tier 1 ~ Tier 4 · 6/15 ~ 9/1` · `Winter … · Tier 1 · 1/1 ~ 2/1` · `Summer … · Tier 5 ~ Tier 6 · 6/14 ~ 3/29` | **Allowed transfer types**(허용 이적 방식, 선택) · Start month · Start day · End month · End day |
| **SQUAD REGISTRATION WINDOW** | `First half Squad registration window · Tier 1 · 8/5 ~ 6/2` … | 시작·끝 월/일 |
| **MID-SEASON REGISTRATION WINDOW** | `Winter Mid-season registration window · Tier 1 · 1/1 ~ 1/1` | 시작·끝 월/일 |

- **Tier**는 리그 단계(1부=Tier 1)입니다. 한 줄의 제목(`Tier 1 ~ Tier 4`)은 그 범위의 리그가 **같은 창을 공유**한다는 뜻입니다.
- 월은 1~12, 일은 1~31이며 `[− +]`로 올리고 내립니다.
- **이적 창(Transfer window)** 은 이적 제안·계약이 가능한 기간, **등록 창(Squad registration)** 은 대회에 출전할 선수를 등록하는 기간, **시즌 중 등록 창(Mid-season)** 은 시즌 도중 추가 등록이 되는 기간입니다.

**예시**
| 하고 싶은 일 | 방법 |
|---|---|
| **여름 이적 창을 9월 말까지** 연장 | Summer · Tier 1~4 의 End month `9`, End day `30` |
| **겨울 이적 창을 1월 한 달 전체** | Winter · Start `1/1`, End `1/31` |
| 이적 창을 아예 항상 열린 것처럼 | 시작 `1/1`, 끝 `12/31` (효과·부작용 게임 검증 전) |

**확인 수준**: 프리미어 리그의 6/15~9/1 창은 게임 화면과 일치합니다. 쓰기는 PC 검증이며 **게임에서 일정이 실제로 바뀌는지는 아직 확인하지 않았습니다.** 큰 값 변경 전에는 백업하세요.
