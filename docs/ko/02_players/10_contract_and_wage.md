# Contract 탭: 소속 · 계약 기간 · 주급 · 위상 · 방출 조항 · 시장가치

> **접근 경로**: **Players (선수)** › 선수 선택 › **Contract** 탭 (세 번째 탭)  
> **지원 버전**: FMM26 / FMM27

## 1. 이 탭으로 할 수 있는 것
선수의 **소속 구단, 이적·임대 명단 상태, 계약 만료일, 주급, 팀 내 위상, 매각 조항, 방출 조항, 시장가치**를 고치고, 현재 **임대 정보**와 **이 선수에게 들어온 제의**를 한 화면에서 봅니다. 카드는 데이터가 없어도 항상 표시되며, 값이 없으면 제목 아래 `None`이 나옵니다.

![Contract 탭](../../images/02_players/pc_contract.png)

3열 구성입니다: **1열 계약 신분(CLUB · PERIOD, ON LOAN) / 2열 돈과 조건(WAGES, CONTRACT TERMS, MARKET VALUE) / 3열 OFFERS RECEIVED**.

## 2. 카드별 설명

### 2-1. CLUB · PERIOD
| 항목 | 편집 | 설명 |
|---|---|---|
| **Club** | 읽기 | 소속 구단(로고+이름). 누르면 구단 화면. 소속을 바꾸려면 구단 › Transfer 탭 또는 [Offers](../05_offers/02_add_offer.md)를 쓰세요 → [이적·임대·예약 이적](11_transfer_loan_future.md) |
| **Joined** | 읽기 | 입단일 |
| **Contract role** | 읽기 | 계약 직무(선수 / 선수 겸 코치 등) |
| **Transfer status** | 편집 | `None / Transfer listed / Transfer request`(해당 없음 · 이적 대상 · 이적 요청). AI 구단이 이 선수를 노리는 빈도와 선수 태도에 영향 |
| **Loan status** | 편집 | `None / Loan listed`(해당 없음 · 임대 대상). **임대 중인 선수는 "None"으로 표시**됩니다(이 칸은 임대 대상 지정용) |
| **Contract start** | 읽기 | 계약 시작일 |
| **Contract expiry** | 편집 | 달력으로 계약 만료일 변경 |

> 계약 만료일을 **현재 게임 날짜보다 과거**로 두면 진행 시 즉시 계약 만료(FA) 처리될 수 있습니다. 예) 2034-06-30 → 2027-06-30로 줄이면 시즌 후 재계약 협상이 필요한 상태가 됩니다.

### 2-2. WAGES
**Weekly**: 주급. 카드 제목 옆 딱지(`KOREAN WON · WEEKLY WAGE`)가 **지금 설정된 통화·급료 기준**입니다. 입력칸에는 원단위 숫자를, 오른쪽에 읽기 쉬운 환산(`₩886.36M / wk`)이 표시됩니다. 통화·기준(주급/월급/연봉)은 [Settings](../08_settings/01_display_and_units.md)에서 바꿉니다.

### 2-3. CONTRACT TERMS
| 항목 | 설명 |
|---|---|
| **Current squad status** | **현재 위상**. 선택지(코드 1~7): Key player(핵심 선수) · First team(1군) · Rotation(로테이션) · Backup(백업) · Hot prospect(뛰어난 유망주) · Prospect(유망주) · Not needed(필요 없음). 값이 0이거나 계약 기록이 없으면 "미정" |
| **Promised squad status** | **약속한 위상**. 계약 때 구단이 약속한 위상(시장가치 계산 입력이기도 함) |
| **Add sell-on clause** | **매각 조항** 추가. 추가하면 구단·비율이 나타나고 **구단 변경 / 조항 삭제** 버튼이 생깁니다. 선수가 나중에 팔릴 때 그 구단에 이적료의 일정 %를 줍니다(예: 첼시 20%). |
| **Minimum release** | **최소 방출 비용**. 이 금액 이상의 제안이면 구단이 거절할 수 없게 하는 방출 조항 |
| **Relegation release** | **강등 방출 비용**. 소속 구단이 강등될 때 적용되는 방출 조항 |

> 위상(현재/약속)은 **게임이 다시 계산할 수 있는 값**입니다. 21일 간격의 세이브 비교에서 새 계약 없이도 현재 위상의 약 20%가 바뀌었습니다.

### 2-4. MARKET VALUE
- **Market value**: 세이브에 저장된 시장가치 캐시를 **직접 편집**합니다(`( ₩314.81B )` 읽기 쉬운 환산 + 입력칸). 협상에서 판매 구단의 평가 입력으로 쓰입니다.
- **Purchase price**: 구매 가능 금액. 계산이 끝나기 전에는 `Calculating`, 계산할 수 없으면 `—`. **판매 수락 관문만 계산**하며 게임의 실제 역제안 금액과는 일치하지 않을 수 있습니다.

### 2-5. ON LOAN · OFFERS RECEIVED
[임대·받은 제의는 다음 문서](11_transfer_loan_future.md)에서 자세히 다룹니다.

## 3. 활용 예시
| 하고 싶은 일 | 방법 |
|---|---|
| **재계약 대신 계약 연장** | Contract expiry를 +3년 날짜로. 대량이면 [다중수정](04_bulk_edit.md)의 `+1/3/5 yr extension` |
| **주급 인상**(불만 해소용) | WAGES Weekly 값을 올림. 설정 통화가 원이면 원 단위 |
| **선수에게 팀 내 위상 약속** | Promised squad status를 Key player로, 선수가 불만을 가졌을 때 Current도 맞춤 |
| **판매 불가 선수 만들기** | Minimum release에 아주 높은 금액(예: 시장가치의 3배) 입력 |
| **셀온 조항 걸기** | Add sell-on clause → 전 소속 구단·비율 선택 |
| **시장가치를 낮춰 영입 쉽게** | Market value를 낮춤(판매 구단의 평가 입력이 바뀜. 효과는 게임에서 확인 필요) |

## 4. 알아 두기
- 주급·방출 조항 등은 **금액 입력칸**이라 1280px급 좁은 화면에서는 긴 금액이 잘려 보일 수 있습니다(값은 정상).
- **Contract start**는 읽기 전용입니다.
- 이적 상태 일부 비트의 의미는 완전히 확정되지 않았습니다.
