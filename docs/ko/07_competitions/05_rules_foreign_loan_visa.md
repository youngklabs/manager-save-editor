# 대회 Rules 탭 ②: 용병·선수단 · 임대 제한 · 비자·계약·FFP

> **접근 경로**: **Competition (대회)** › 대회 선택 › **Rules** 탭 › **Foreign & squad** / **Permit, contract & FFP** 하위 탭  
> **지원 버전**: FMM27 · 앞 세 하위 탭은 [규칙 ①](04_rules_match_discipline_transfer.md)

두 하위 탭 모두 위쪽에 `National rules shared across all Men competitions in <국가>.` 띠가 있습니다. 즉 **그 나라 남자 대회 전체가 공유하는 국가 규칙**이라 한 곳에서 고치면 같은 나라 모든 대회에 반영됩니다.

## 1. Foreign & squad (용병·선수단)
![Foreign & squad](../../images/07_competitions/pc_comp_rules_squad.png)

### 1-1. SQUAD, FOREIGN & HOMEGROWN LIMITS — 선수단 규정
제목줄 `Tier 1 league rules · Active for this competition`은 지금 이 대회에 적용 중인 규정 묶음이라는 뜻입니다.

| 항목 | 편집 | 설명 |
|---|---|---|
| **Nation-trained HG in squad (At least)** | `[− 8 +]` | 자국 육성(홈그로운) 선수 **최소** 인원 |
| **Max squad size (At most)** | `[− 25 +]` | 1군 등록 **최대** 인원 |

규정 묶음에 따라 외국인(비 EU 포함) 한도, U-22 인원 등 줄이 더 나타나는 대회도 있습니다.

### 1-2. LOAN LIMITS — 임대 제한
두 종류의 줄이 섞여 있습니다.

| 표시 | 뜻 |
|---|---|
| 흐린 글씨 + **Apply** | **규칙 유무(조건) 항목**. 숫자 입력 없이 규칙이 있다/적용된다는 표시로, **Apply 버튼의 정확한 동작은 이 문서에서 확인하지 못했습니다**. 제목에 조건이 들어 있음 예: `Loan expiry date (Domestic · Tier 1 ~ Tier 4)`, `Emergency GK loan if no senior GK`(1군 GK가 없을 때 비상 GK 임대 허용), `Long-term loans must expire inside window`, `Loanee can play for parent reserve team` |
| 진한 글씨 + `[− n +]` | **숫자 한도**. 예: `Long-term loans at once (Domestic players)` 2 · `Long-term loans per season (Domestic players)` 4 · `Long-term loans from one club per season` 1 · `Foreign U23 loans from higher division` 2 |
| `No restriction` + **Set** | 제한 없음. Set을 눌러 한도를 새로 둠(예 `Total loan signings per season (Foreign players)`, `Loan players held at once (Foreign players)`) |
| `0 (Forbidden)` + **Changed** | 지금 값이 0=금지. 눌러 값을 바꿈(`Foreign U23 loans from same/lower division`) |

**예시**
| 하고 싶은 일 | 방법 |
|---|---|
| **1군 인원 제한 풀기** | Max squad size를 `40` 등으로 |
| **자국 육성 선수 의무 완화** | Nation-trained HG `8 → 4` |
| 외국인 임대를 **시즌당 N명으로 제한** | `Total loan signings per season (Foreign players)` Set → 값 입력 |

## 2. Permit, contract & FFP (비자·계약·재정)
![Permit, contract & FFP](../../images/07_competitions/pc_comp_rules_fin.png)

### 2-1. WORK PERMIT RULES — 취업 비자 규정
경우별 묶음마다 판정 방식과 처리 기간이 있습니다.

| 묶음 | 항목 |
|---|---|
| **Foreign transfer (no permit)** — 비자 없는 외국 선수 영입 | **Assessment type**(판정 방식, 그림: `UK Brexit points system`) · **Review period**(심사 기간, 예 `Within 1 week`) · **Application / appeal fee**(신청·항소 수수료, 통화는 설정을 따름) |
| **Foreign transfer (with permit)** — 비자 보유자 | Assessment type · Review period(`Immediate`) |
| **Contract renewal** — 재계약 | Assessment type · Review period |
| **Staff hiring** — 스탭 고용 | Assessment type(`UK non-player (staff)`) |
| **Appeal (incl. ESC)** — 항소(예외 심사 포함) | Assessment type(`England appeal system`) · Review period · fee |

### 2-2. CONTRACT, WAGE & SIGNING RULES
| 항목 | 설명 |
|---|---|
| **Pre-contract period (days)** `[− 183 +]` | 계약 만료 몇 일 전부터 **다른 구단과 사전 계약**이 가능한지(그림: 183일 ≈ 6개월) |

대회에 따라 최저 급여·연봉 상한·계약 최대 연한 줄도 이 카드에 나타납니다.

### 2-3. FINANCIAL FAIR PLAY (FFP)
**Financial rules (Tier n)** 묶음이 여러 개 있으며 각 묶음은 다음 항목을 가집니다. 해당 값이 없는 묶음은 그 줄이 생략됩니다.

| 항목 | 설명 |
|---|---|
| **Assessment period (years)** | 재정 평가 기간(년) |
| **Allowed deficit limit** | 허용 적자 한도(금액) |
| **Owner investment limit** | 구단주 투자 한도(금액) |
| **Breach sanction** | 위반 제재 종류와 크기. 예: `Points deduction` 5점 · `Fine` 벌금 금액 · `Transfer embargo` 2 months(이적 금지, 읽기 전용 표시) |

**예시**
| 하고 싶은 일 | 방법 |
|---|---|
| **FFP 위반 승점 삭감 없애기** | Breach sanction: Points deduction `5 → 0` |
| 적자 한도를 넓히기 | Allowed deficit limit에 큰 금액 입력 |
| 사전 계약 기간을 6개월 → 1년 | Pre-contract period `365` |
| **비자 심사를 즉시로** | Review period `Immediate` |

## 3. 확인 수준
- 항목 이름·묶음 구조·값 읽기는 **PC에서 확인**했고, 프리미어 리그 값 일부는 게임 규칙 화면과 일치했습니다.
- 임대·비자·FFP를 **고쳤을 때 게임 안 동작이 달라지는지는 게임 검증 전**입니다. 필드 일부(예: 외국인 한도 세부, 일부 계약 항목)는 FMM27에서 **뜻을 완전히 확정하지 못했습니다.**
- 같은 규칙이라도 대회·국가 화면에 따라 표시 줄이 다릅니다. 이상하면 값을 고치지 말고 원본으로 비교하세요.
