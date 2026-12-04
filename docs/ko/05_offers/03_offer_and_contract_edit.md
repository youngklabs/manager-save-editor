# 제안 상세 · 조건 및 선수 개인 계약 협상 수정

> **접근 경로**: **Offers (제안)** › 행 왼쪽의 **열기 아이콘** (또는 선수 상세 › **Contract** 탭 › **OFFERS RECEIVED** 에서 제안 선택)  
> **지원 버전**: FMM27 세이브 전용

## 1. 이 기능으로 할 수 있는 것
제안 한 건의 **모든 조건**을 한 화면에서 보고 고칩니다.

- 제안이 협상의 **어느 단계**에 있는지 바꾸기 (구단 협의 중 → 선수 협의 중 → 확정 …)
- **이적료**, **트레이드 선수**, **매각 조항**, **재구입 금액**, **합류 시점** 수정
- 임대라면 **임대 기간 · 급여 부담 비율 · 바이아웃 · 복귀 가능 여부** 수정
- 구단 합의 후 이어지는 **선수 개인 계약**(팀 내 위상 · 주급 · 계약 기간 · 방출 조항) 수정
- 마음에 안 드는 제안을 **파기**하고, 저장 전이라면 **되돌리기**
- 오른쪽에서 이 제안이 **받아들여질 가능성**을 미리 확인 ([협상 전망](04_negotiation_outlook.md))

## 2. 화면 구성
![제안 상세 — 저장 대기 중인 이적 제안(구단 협의 중)](../../images/05_offers/03_detail_pending_en.png)

화면은 **머리 영역 + 세 열**로 구성됩니다.

| 영역(영어 UI) | 내용 |
|---|---|
| **머리 영역** | 선수 얼굴·이름, **Transfers / Loan** 딱지, `판매 구단 → 제안 구단` 로고, 오른쪽에 **제안 금액**과 **Discard offer(제안 파기)** 버튼. 바탕은 사선으로 나뉘어 **왼쪽은 판매 구단 색, 오른쪽은 제안 구단 색**입니다(무소속이면 중립색). 새로 추가한 제안이면 **Pending save** 딱지가 붙습니다. |
| **1열 · OFFER INFO** | 구단 사이의 거래 조건(유형·구단·단계·이적료·조항·합류) |
| **2열 · PLAYER CONTRACT NEGOTIATION** | 제안 구단이 선수에게 제시하는 개인 계약 조건 |
| **3열 · NEGOTIATION OUTLOOK** | 에디터가 계산한 협상 전망 (읽기 전용) |

고친 값은 **노란색**으로 표시되고, 옆의 되돌리기 아이콘으로 한 칸씩 원래 값으로 돌릴 수 있습니다. 모든 변경은 **Save**를 누르기 전까지 세이브에 쓰이지 않습니다.

## 3. 1열 — OFFER INFO (제안 정보)
| 항목(영어 UI) | 편집 | 설명 |
|---|---|---|
| **Type** | 읽기 전용 | **Transfers**(이적) / **Loan**(임대). 이미 만들어진 제안에서는 바꿀 수 없습니다. 유형을 바꾸려면 새로 추가하세요. |
| **Selling club** (임대는 **Parent club**) | 고정 | 선수의 현재(원) 소속 구단. 무소속이면 **Free agent**, 계약 만료 예정이면 `Contract expiring · 구단명`으로 보입니다. |
| **Offering club** | 조건부 | 제안 구단 변경. **구단 협의 중 단계에서만** 가능합니다(무소속·계약 만료 선수는 선수 협의 중에도 가능). 같은 선수·같은 구단의 진행 중 제안이 이미 있으면 거부됩니다. 구단 선택창은 내 구단이 맨 위에 있습니다. |
| **Stage** | 편집 | 진행 단계 드롭다운. 아래 4절 참고 |
| **Detail** | 표시 | 지금 상태를 풀어 쓴 한 줄 설명. 5절 참고 |
| **Offered amount** | 편집 | 제안 이적료 (이적 제안만). 입력칸 옆에 간략 표기가 함께 보입니다. |
| **Player in exchange** | 편집 | 트레이드로 함께 보내는 선수. **Add player**로 제안 구단 선수단에서 고르고 ✕로 지웁니다. |
| **Sell-on clause (%)** | 편집 | 매각 조항 비율. −/+ 또는 직접 입력 |
| **Buy-back amount** | 편집 | 재구입 금액. 비워 두면 없음(None) |
| **Joining time** | 편집 | 합류 시점 라디오. 6절 참고 |

**임대 제안**은 이적료 대신 다음 항목이 나옵니다: **Loan period**(임대 기간), **Loan wage share**(급여 부담 %), **Buy-out**(바이아웃), **Recall allowed**(복귀 가능). 새로 추가한 임대 제안이라면 **Loan fee**(임대료)도 보입니다. 임대의 합류 시점은 "Automatic when the window opens"로 고정되어 입력이 없습니다.

**무소속·계약 만료 선수**의 제안은 판매 구단이 없으므로 이적료·트레이드·매각 조항·재구입 입력이 숨겨집니다.

## 4. 진행 단계(Stage) 바꾸기
**Stage**는 네 가지 중 하나입니다.

| 단계(영어 UI) | 의미 |
|---|---|
| **Club negotiation** | 구단끼리 협상 중 |
| **Player negotiation** | 구단 합의 후, 선수와 계약 조건을 협의 중 |
| **Awaiting confirmation** | 구단·선수 합의가 끝나 Finalize Deal 직전. **내 구단이 얽힌 제안에서만** 나타남 |
| **Confirmed** | 거래 확정, 합류 대기 중 |

제안 종류에 따라 **고를 수 없는 단계는 목록에서 빠집니다.**

| 제안 종류 | 고를 수 있는 단계 |
|---|---|
| 일반 이적 | 4개 모두 (확정 대기 중은 내 구단이 얽힐 때만) |
| **임대** | Club negotiation / Confirmed (임대에는 선수 협의 단계가 없음). 내 구단이 얽히면 Awaiting confirmation도 선택 가능 |
| **무소속 선수** | Club negotiation 제외 (판매 구단이 없음) |
| **계약 만료(사전 계약) 선수** | Club negotiation 제외. Confirmed의 합류 시점은 "계약 만료 시"로 고정 |
| 경쟁 제의(다른 구단이 함께 입찰 중) | **Club negotiation**으로 묶여 표시되며, 세부 상태에 "Competing bid"가 보입니다 |

> **내 구단이 얽힌 제안도 단계를 바꿀 수 있습니다.** 다만 이미 게임 받은편지함에 쌓인 소식 문구는 바뀌지 않으므로 "Only the stage changes; existing in-game news text will not change." 안내가 함께 보입니다.

## 5. 세부 상태(Detail) 문구 읽는 법
**Detail** 줄은 게임이 지금 이 제안을 어떻게 처리 중인지 알려 줍니다.

| 단계 | 문구 | 뜻 |
|---|---|---|
| 구단 협의 중 | Offer submitted · waiting for selling club | 제의를 냈고 판매 구단 응답을 기다림 |
| | Selling club is reviewing the offer | 판매 구단이 제의를 검토 중 |
| | Selling club counter-offered · negotiating | 판매 구단이 역제안하며 협상 중 |
| | Competing bid · other clubs are bidding too | 다른 구단도 같은 선수에게 입찰 중 |
| 선수 협의 중 | Club accepted · player talks not started | 구단은 수락했고 선수 협상은 아직 시작 전 |
| | 선수와 계약 조건 협의 중 / 선수 답변 대기(남은 n일) | 선수와 협상이 진행 중 |
| 확정 대기 중 | 구단 · 선수 합의 완료 · 확정 대기 | 사용자의 Finalize Deal 응답을 기다림 |
| 확정 | Agreed · waiting for joining to be processed | 합의 완료, 합류 처리 대기 |
| | 이적 시장 개방 대기 · 열리면 합류 / 시즌 종료 시 합류 대기 | 합류 시점이 올 때까지 대기 |
| | 합의 완료 · 2027.07.01 합류 예정 | 날짜가 정해진 **미래 합류** |
| | Player refuses to join (reconsideration) | 선수가 합류를 거부해 게임이 번복 판정 중 (이 상태에서는 단계 변경 불가) |

## 6. 합류 시점(Joining time) 바꾸기
라디오 버튼으로 고릅니다.

| 선택지 | 효과 |
|---|---|
| **Immediately** | 다음 진행일에 합류 처리 (이적 창이 닫혀 있으면 열릴 때까지 대기) |
| **At end of season** | 시즌 종료일에 합류 → **미래 계약** |
| **Next transfer window opening** | 다음 이적시장 개방일에 합류 (이적만) → **미래 계약** |
| **When contract expires** | 사전 계약 제안에서만. 고정값이라 바꿀 수 없음 |

- 단계가 **Confirmed**일 때 합류 시점을 바꾸면 내부 단계 값도 함께 바뀝니다. 즉시 → 시즌 종료로 바꾸면 "시즌 종료 시 합류 대기" 상태가 됩니다.
- 구단 협의 중·선수 협의 중 단계에서는 "나중에 확정될 때 적용될 합류 시점"만 미리 정해 둡니다.
- 합류일이 **이미 날짜로 정해진 확정 제안**(예: 임대 중인 선수의 다음 시즌 완전 이적, `2027.07.01 합류 예정`)은 라디오 대신 예정일이 글로 고정 표시되며, 이 상태의 합류 방식 변경은 열어 두지 않았습니다.

## 7. 2열 — PLAYER CONTRACT NEGOTIATION (선수 계약 협상)
제안 구단이 **선수 본인에게** 제시하는 개인 계약입니다.

| 항목(영어 UI) | 설명 |
|---|---|
| **Squad status** | 팀 내 위상 (Key player / First team / Rotation / Backup / Hot prospect / Prospect / Not needed) |
| **Weekly** | 주급. 옆에 주급 기준 환산액이 같이 보입니다. 임대는 **Wage (offering club share)** |
| **Contract start / Contract expires** | 계약 시작·만료일 (달력 선택). 만료일이 시작일보다 빠를 수 없음 |
| **Minimum release clause** | 최소 방출 조항 금액. 없으면 None |
| **Relegation release clause** | 강등 시 방출 조항 금액. 없으면 None |

**이 열이 흐리게 잠기는 경우**

| 상황 | 화면 안내 |
|---|---|
| 아직 **구단 협의 중** | "Cannot be edited during club negotiations." — 선수 협상은 구단 합의 이후라 입력할 수 없습니다. |
| 제안에 **내장 계약이 아직 없음** | "This offer has no contract yet, so it cannot be edited (the game creates it on agreement)." — 게임이 합의 순간에 계약을 만들기 때문에 미리 고칠 수 없습니다. |
| 임대 | 임대 기간·급여 비율은 1열을 따릅니다. 여기서는 위상과 급여 부담분만 편집합니다. |

> **계약 상태를 바꾸는 가장 흔한 방법**: 구단 협의 중 제안을 **Player negotiation** 이나 **Confirmed**로 올린 뒤 2열에서 주급과 계약 기간을 맞춥니다.

## 8. 제안 파기 (Discard offer)
제안은 **삭제하지 않고 "종료 처리"** 합니다. 머리 영역 오른쪽 **Discard offer**를 누르면 **현재 단계에 맞는 사유** 목록이 뜨고, 사유를 고른 뒤 확인하면 제안이 "To be discarded(파기 예정)"가 됩니다. **저장하면 목록에서 사라집니다.** 마음이 바뀌면 저장 전에 **Undo discard**로 되돌립니다.

| 단계 | 고를 수 있는 사유 |
|---|---|
| **Club negotiation** | Selling club rejects(판매 구단 거절) · Offering club withdraws(제안 구단 철회) · Just discard(그냥 파기) |
| **Player negotiation** | Player rejects contract(선수 계약 거부) · Selling club reverses(판매 구단 번복) · Offering club withdraws · Just discard |
| **Awaiting confirmation** | Selling club rejects · Player rejects contract · Offering club withdraws · Just discard |
| **Confirmed** | Rejected by bidding club(제안 구단에서 거부) · Selling club reverses · Player reverses confirmation(선수 확정 번복) · Player refuses to join(합류 거부 · 번복 판정) · Just discard |

- **임대**는 선수 관련 사유가 빠지고, **무소속**은 판매 구단 관련 사유가 빠지며, **계약 만료(사전 계약)** 는 판매 구단 번복이 빠집니다.
- 사유에 따라 게임이 다음 진행일에 처리하는 방식이 다릅니다(게임 코드 분석 기준이며 모든 경우를 게임에서 직접 확인한 것은 아닙니다). 예) **Player refuses to join**는 게임이 "번복 판정"을 돌려 거래가 다시 이어질 수도 있고, **Player reverses confirmation**은 곧바로 선수 거부 확정으로 끝납니다. 확실히 끝내고 싶다면 **Just discard** 또는 **Selling club rejects**류의 사유를 고르세요.

## 9. 저장 대기 제안의 상세
새로 추가한 제안(저장 전)은 같은 화면이지만 머리에 **Pending save**가 표시되고, 아래 두 버튼이 있습니다.

- **Edit entered values** — 추가 팝업을 다시 열어 조건을 고칩니다.
- **Cancel adding** — 이 제안을 없앱니다.

![저장 대기 제안 상세의 입력값 수정 · 추가 취소 버튼 (한국어 UI)](../../images/05_offers/03_pending_detail_buttons_ko.png)

저장 대기 제안은 협상 전망이 현재 제안 구단·금액·비율을 그대로 반영해 보여 줍니다.

## 10. 수정 예시
| 하고 싶은 일 | 방법 |
|---|---|
| 판매 구단이 거절할 것 같으니 금액을 올리고 싶다 | 1열 **Offered amount**를 올리고, 3열 **Min. acceptable fee** 와 **Current offer too low / passes** 문구를 보며 맞춘다 |
| 지금 합류시키지 않고 시즌이 끝나면 오게 하고 싶다 | **Stage = Confirmed** 로 두고 **Joining time = At end of season** |
| 임대를 원소속팀이 중간에 복귀시키지 못하게 하고 싶다 | 임대 제안의 **Recall allowed = No** |
| 임대 중 완전 영입 금액을 정해 두고 싶다 | **Buy-out**에 금액 입력 |
| 영입한 선수가 나중에 팔릴 때 원 소속 구단이 이득을 보도록 하고 싶다 | **Sell-on clause (%)** 입력 |
| 이 제안을 없애고 싶다 | **Discard offer** → 사유 선택 → 저장 |

## 11. 알아 두기
- 에디터는 **제안 레코드의 값**을 고칩니다. 게임이 날짜를 진행하면서 그 값을 바탕으로 수락·거절·합류를 처리하므로, 값을 바꿨다고 결과가 즉시 보장되는 것은 아닙니다.
- **내 구단이 얽힌 제안은 게임 받은편지함의 진행 흐름과 이어져 있습니다.** 에디터가 단계를 바꿔도 이미 쌓인 소식 문구는 그대로입니다.
- 이 화면의 모든 값은 **FMM27 세이브에서 확인한 구조**를 바탕으로 합니다. 일부 단계·조합은 PC에서 쓰기·재파싱까지만 검증했고, 게임에서 끝까지 진행해 확인하지 못한 경우가 있습니다. 중요한 세이브는 꼭 백업하세요.
