# 선수 필터: 조건 만들기 · AND/OR 상자 · 항목 전체 안내

> **접근 경로**: **Players (선수)** › 왼쪽 패널 **FILTERS**  
> **지원 버전**: FMM26 / FMM27 (일부 항목은 FMM27 세이브에서만 활성)

## 1. 이 기능으로 할 수 있는 것
수만 명의 선수 중에서 **"CA 150 이상이면서 23세 이하이고 계약이 1년 이내로 남은 선수"** 같은 조건을 만들어 목록을 즉시 좁힙니다. 조건은 두 단계로 묶습니다.

- 한 **상자 안의 조건들은 AND**(모두 만족)
- **상자와 상자 사이는 OR**(어느 한 상자만 만족해도 포함)

필터는 **읽기 전용**입니다. 세이브를 바꾸지 않으며, 결과 목록이 [다중수정](04_bulk_edit.md)의 대상이 됩니다.

## 2. 화면과 기본 조작

### 2-1. 처음 상태
빈 상자 하나와 **Add filter** 버튼만 있습니다. **Clear all**은 언제든 이 처음 상태로 되돌립니다.

![필터 처음 상태](../../images/02_players/pc_filter_01_players_empty.png)

### 2-2. 조건 한 줄 만들기
1. 상자 안의 **Add filter**를 누르면 **필터 추가 창**이 열립니다.
2. 위쪽 검색창에 항목 이름을 치거나, 대분류 탭(**All · Attributes · Personal · Contract · Career · Positions & Preferred Moves · Status · Rating · Relations**)과 중분류를 눌러 찾습니다.
3. 항목을 누르면 상자에 **조건 한 줄**이 생깁니다.

![필터 추가 창](../../images/02_players/pc_filter_02_picker_category.png)

> 목록에는 **묶음 이름**만 나오는 항목이 있습니다. 예) `Technical and mental`을 고르면 행이 생기고, **그 행 안에서** Heading·Crossing 같은 세부 능력을 다시 고릅니다. 성격 수치, 포지션 숙련도, 언어 숙련도, 국가대표 기록 등이 이 방식입니다.

### 2-3. 조건 한 줄의 구성
`[항목] [비교 ▼] [값] ✕` — 3칸입니다.

| 칸 | 설명 |
|---|---|
| 항목 | 고정 라벨, 또는 세부 항목 선택(예: 어떤 능력치인지) |
| 비교 | 숫자는 `At least(이상)` · `At most(이하)` 등, 목록은 `포함 · 불포함`, 역할은 `포함 · 불포함 · 일치` |
| 값 | 숫자·날짜 입력, 구단·국가·언어 같은 **검색 선택창** |
| ✕ | 그 행만 삭제 |

값을 비워 두면 주황색 **Input required**가 붙고, **그 행은 검색에 반영되지 않습니다**(결과가 갑자기 전부 사라지는 일은 없습니다).

![CA 조건 행](../../images/02_players/pc_filter_04_row_ca.png)

### 2-4. AND 상자와 OR 상자
- **Add filter**: 같은 상자에 조건 추가 → **AND**
- **Add condition**: 새 상자 추가 → 상자 사이에 **OR**가 표시됩니다.
- **Remove condition**: 그 상자를 통째로 삭제

![두 번째 상자](../../images/02_players/pc_filter_05_second_box.png)

## 3. 예시
| 하고 싶은 일 | 만드는 법 |
|---|---|
| **싼 값에 영입할 젊은 유망주** | 상자 1개: `PA 이상 150` AND `Age 이하 21` AND `계약 잔여 개월 이하 12` |
| **포워드 또는 윙어 중 오른발** | 상자 A: `주 포지션 포함 ST` + `선호하는 발 오른발` / 상자 B: `주 포지션 포함 AML, AMR` + `선호하는 발 오른발` (상자 사이 OR) |
| **PA와 CA 차이가 큰 성장주** | `PA − CA 이상 40` |
| **부상 중인 선수 확인** | Status › 부상 여부 = 예 |
| **내 팀이 데려올 수 있는 선수** | Contract › `우리팀 이적 가능성 이상 어려움`(수락 가능·어려움 포함) — 계산값, [머리 영역 안내](05_header_and_summary.md) |
| **받은 제의가 있는 선수** | Contract › 제의 › `현재 받은 제의 = 예` |
| **선수 겸 감독** | Personal › 역할 `포함 선수` 행과 `포함 감독` 행을 같은 상자에 AND |
| **환생 선수** | Personal › 환생 항목(앱이 세이브를 연 뒤 환생 색인이 준비되면 활성) |

## 4. 비교 방식 해설
- **역할(Role)**: 값은 선수·감독·코치·스카우터·의료진. `포함`(하나라도), `불포함`(하나도 없음), **`일치`(고른 역할만 정확히 가짐)**. 예) `일치 선수`는 "선수 전용 인물". FMM27 예시 세이브에서 "코치만" 가진 인물은 0명입니다(코치는 항상 감독 기록을 함께 가짐).
- **직무(Contract › Job)**: `계약 없음 · 선수 · 선수 겸 코치 · 선수 겸 감독 · 선수 겸 수석 코치`. 구단 직무 칸 기준으로 판정합니다.
- **우리팀 이적 가능성**: 비교 `일치·아님·이상·이하`, 값은 숫자가 아니라 **수락 가능 · 어려움 · 거절 · 계산 불가** 중 선택. 큰 쪽이 좋은 순서(수락 가능 > 어려움 > 거절 > 계산 불가)로 `이상/이하`를 계산합니다. 감독 구단이 없으면 전원 `계산 불가`입니다. 근사 계산이라 정확도는 [머리 영역](05_header_and_summary.md)의 안내와 같습니다.
- **레이팅**: `Current rating`/`Growth rating`은 포지션·역할을 먼저 고르는 방식. 에디터가 자체 모델로 계산하므로 세이브를 연 직후 계산이 끝날 때까지 흐리게(비활성) 보일 수 있습니다.
- 세이브에서 값을 **읽지 못하는** 항목은 "없음"으로 간주하지 않고 unknown 처리하거나 비활성(준비 중)으로 둡니다.

## 5. 선수 필터 항목 전체표 (94개 묶음)
필터 추가 창에서 고를 수 있는 모든 묶음입니다(영어 UI 이름 기준, 세이브·계산 완료 여부에 따라 활성/준비 중이 달라질 수 있음). "세부 선택지"는 행 안에서 한 번 더 고르는 항목 수입니다(예: Technical and mental → 16개 능력치).

#### Attributes

| 중분류 | 항목(영어 UI) | 입력 방식 | 세부 선택지 |
|---|---|---|---|
| CA & PA | CA | 숫자 | — |
| CA & PA | PA | 숫자 | — |
| CA & PA | PA − CA | 숫자 | — |
| Goalkeeper | Goalkeeper | 숫자 | 6개 |
| Physical | Physical | 숫자 | 5개 |
| Technical and mental | Technical and mental | 숫자 | 16개 |
| Hidden and other | Hidden and other | 숫자 | 7개 |
| Personality | Personality attributes | 숫자 | 8개 |
| Personality | Personality type | 목록에서 선택 | 59개 |
| Game attributes | Game attributes | 숫자 | 25개 |

#### Personal

| 중분류 | 항목(영어 UI) | 입력 방식 | 세부 선택지 |
|---|---|---|---|
| Basic information | Date of birth | 날짜 | — |
| Basic information | Age | 숫자 | — |
| Basic information | Nationality | 국가 선택 | — |
| Basic information | Other nationalities | 국가 목록(여러 개) | — |
| Basic information | Ethnicity | 목록에서 선택 | 11개 |
| Basic information | Height, weight and squad number | 숫자 | 4개 |
| Basic information | Squad number assigned | Yes/No | 2개 |
| Name | Name | 글자 | 4개 |
| Name | ID | 숫자 | 3개 |
| Name | Has common name | Yes/No | — |
| Language | Language proficiency | 숫자 | 126개 |
| Language | Spoken languages | 언어 목록 | — |
| Language | native | 언어 목록 | — |
| National | International record | 숫자 | 4개 |
| National | International retirement | Yes/No | — |
| National | National team membership | Yes/No | — |
| Reputation | Reputation | 숫자 | 3개 |
| 대륙 | Nationality continent | 목록에서 선택 | 8개 |
| Basic information | Gender | 성별 선택 | — |
| Role | Role | 역할 목록(포함·불포함·일치) | 5개 |
| Regen | Regen status | 환생 선택 | — (준비 중 표시 가능) |

#### Contract

| 중분류 | 항목(영어 UI) | 입력 방식 | 세부 선택지 |
|---|---|---|---|
| Contract information | Club | 구단 선택 | — |
| Contract information | Joined | 날짜 | — |
| Contract information | Job | 목록에서 선택 | 5개 |
| Contract information | Transfer status | 목록(포함·불포함) | 3개 |
| Contract information | Our team transfer outlook | 4단계 판정 | 4개 |
| Contract information | Contract dates | 날짜 | 2개 |
| Contract information | Contract months remaining | 숫자 | — |
| Contract terms | Wages | 금액(주급) | — |
| Contract terms | Release fees | 금액 | 2개 |
| Contract terms | Release clause present | Yes/No | 2개 |
| Contract terms | Sell-on percentage (%) | 숫자 | — |
| Contract terms | Sell-on clause club | 구단 선택 | — |
| Market value | Market value | 금액 | — |
| Market value | Purchase price | 금액 | — |
| Team | Club continent | 목록에서 선택 | 8개 |
| Team | Club league | 리그 선택 | — |
| Team | Club country | 국가 선택 | — |
| Loan | On loan | Yes/No | — |
| Loan | Loan club | 구단 선택 | — |
| Loan | Loan dates | 날짜 | 2개 |
| Loan | Wage contribution (%) | 숫자 | — |
| Loan | Can be recalled | Yes/No | — |
| Loan | Loan buyout present | Yes/No | — |
| Loan | Loan buyout fee | 금액 | — |
| Offers | Active offers | Yes/No | — |
| Offers | Bidding clubs | 구단 목록 | — |
| Offers | Offer type | 목록(포함·불포함) | 2개 |
| Offers | Highest offer | 금액 | — |
| Future contract | Future contract present | Yes/No | — |
| Future contract | Future contract club | 구단 선택 | — |

#### Career

| 중분류 | 항목(영어 UI) | 입력 방식 | 세부 선택지 |
|---|---|---|---|
| Club history | Career club | 구단 선택 | — |
| Awards | Award history | 수상 선택 | — |
| Award placement count | Award placement count | 숫자 | 4개 |

#### Positions & Preferred Moves

| 중분류 | 항목(영어 UI) | 입력 방식 | 세부 선택지 |
|---|---|---|---|
| Position | Position proficiency | 숫자 | 15개 |
| Position | Natural | 목록(포함·불포함) | 15개 |
| Preferred foot | Preferred foot | 발 선택 | — |
| Preferred foot | Foot proficiency | 숫자 | 2개 |
| Preferred moves | Preferred moves | 목록(포함·불포함) | 52개 |

#### Status

| 중분류 | 항목(영어 UI) | 입력 방식 | 세부 선택지 |
|---|---|---|---|
| Condition & Morale | Condition | 숫자 | 4개 |
| Condition & Morale | In-game fitness status | 목록에서 선택 | 10개 |
| Condition & Morale | Morale | 숫자 | — |
| Injury | Currently injured | Yes/No | — |
| Injury | Injury type | 목록에서 선택 | 83개 |
| Injury | Injury start date | 날짜 | — |
| Injury | Injury duration | 숫자 | 2개 |
| Injury | Injury body part | 목록에서 선택 | 13개 |
| Injury | Injury stage | 목록에서 선택 | 2개 |
| Injury | Recurrence-tracked injury | Yes/No | — |
| Unhappiness | Unhappy | Yes/No | — |
| Unhappiness | Unhappiness flag count | 숫자 | — |
| Unhappiness | Unhappiness flag bits (reason names unconfirmed) | 목록(포함·불포함) | 64개 |
| Interest | Interest status | 관심 여부 | — |
| Retiring | Retirement planned | Yes/No | — |
| Retiring | Retirement status | 목록에서 선택 | 5개 |
| Retiring | Retirement dates | 날짜 | 2개 |

#### Rating

| 중분류 | 항목(영어 UI) | 입력 방식 | 세부 선택지 |
|---|---|---|---|
| Current rating | Current rating | 포지션·역할별 수치 | — |
| 성장 레이팅 | 성장 레이팅 | 포지션·역할별 수치 | — |

#### Relations

| 중분류 | 항목(영어 UI) | 입력 방식 | 세부 선택지 |
|---|---|---|---|
| Favoured clubs | Favoured clubs | 구단 목록 | — |
| Disliked clubs | Disliked clubs | 구단 목록 | — |
| Favoured people | Favoured people | 인물 목록 | — |
| Disliked people | Disliked people | 인물 목록 | — |
| Relationship type | Relationship type | 목록(포함·불포함) | 23개 |
| Relationship strength | Relationship strength | 관계 강도 | — |

> **참고**: 다중수정에서 고를 수 있는 수정 항목은 필터와 **이름·분류가 같지만 수가 더 적습니다**(읽기 전용 항목·레이팅·경력 등은 제외). 자세한 차이는 [다중수정](04_bulk_edit.md).

## 6. 알아 두기
- 필터 조건은 **세이브를 닫을 때까지** 유지됩니다. 영입명단 모드와 일반 검색은 각자의 필터를 따로 보존합니다([열·영입명단](03_columns_and_shortlist.md)).
- 조건이 많아도 계산은 백그라운드에서 이뤄져 화면이 멈추지 않습니다. 레이팅·우리팀 이적 가능성처럼 무거운 항목은 첫 계산에 1초 안팎이 걸립니다(PC 측정, 폰 속도는 측정하지 않았습니다).
- 우리팀 이적 가능성은 저장하지 않은 편집이 아니라 **저장된 원본 값** 기준으로 계산합니다.
