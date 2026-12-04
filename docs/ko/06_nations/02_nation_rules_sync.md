# 국가 Rules 탭: 국가 공통 규칙 (대회 규칙과 같은 데이터)

> **접근 경로**: **Nation (국가)** › 국가 선택 › **Rules** 탭 (국가 규칙이 있는 나라만 표시)  
> **지원 버전**: FMM26 / FMM27

## 1. 개념
국가 안의 여러 대회(리그·컵·하부 리그)는 **징계 · 이적창 · 외국인 · 비자 규칙 일부를 국가 단위로 공유**합니다. 그 공통 규칙을 보는 곳이 국가 **Rules** 탭이고, 대회 **Rules** 탭에서 보이는 "National rules shared across all Men competitions in 〇〇" 부분과 **같은 데이터**입니다. 어느 쪽에서 고쳐도 양쪽에 똑같이 나옵니다.

![국가 Rules: Discipline](../../images/06_nations/pc_nation_rules_disc.png)

- 남자 · 여자 규칙이 모두 있으면 맨 위에 **Men's rules / Women's rules** 전환 버튼이 있습니다.
- 그 옆 하위 탭: **Discipline · Transfer & reg. windows · Foreign & squad · Permit, contract & FFP** (대회의 Match & format은 국가 공통이 아니라 없음).
- 국가 규칙이 없는 나라는 Rules 탭이 안 보이며, 열 수 없는 경우 "이 국가에는 편집 가능한 국가 규칙 데이터가 없습니다".

## 2. 하위 탭 요약 (항목 상세는 대회 규칙 문서)
| 하위 탭 | 주요 내용 | 자세한 설명 |
|---|---|---|
| **Discipline** | 대회 구분별 경고 누적 정지 기준 · 직접 퇴장 정지 경기 수 | [대회 규칙 ①](../07_competitions/04_rules_match_discipline_transfer.md) |
| **Transfer & reg. windows** | 여름·겨울 이적창 시작·종료 월일 · 선수 등록 기간 | [대회 규칙 ①](../07_competitions/04_rules_match_discipline_transfer.md) |
| **Foreign & squad** | 자국 육성 선수 최소 · 최대 선수단 · 임대 제한 | [대회 규칙 ②](../07_competitions/05_rules_foreign_loan_visa.md) |
| **Permit, contract & FFP** | 워크퍼밋 · 사전 계약 기간 · 재정 규정(FFP) | [대회 규칙 ②](../07_competitions/05_rules_foreign_loan_visa.md) |

![국가 Rules: Permit, contract & FFP](../../images/06_nations/pc_nation_rules_fin.png)

## 3. 어떻게 쓰나 — 대표 사례
| 하고 싶은 일 | 방법 |
|---|---|
| **잉글랜드 전 대회에서 옐로카드 5장 정지를 3장으로** | Discipline › 해당 대회 구분의 `Yellow card ban at 5 cards` 값을 `3`으로. 같은 규칙을 쓰는 대회 모두에 반영 |
| 이적 시장을 일찍 열기 | Transfer & reg. windows › Summer Transfer windows의 Start month/day |
| 외국인 쿼터를 완화 | Foreign & squad › 관련 한도 |
| 워크퍼밋 심사를 쉽게 | Permit, contract & FFP › Assessment type / Review period |

> **영향 범위 주의**: 국가 공통 규칙은 그 나라 **여러 대회에 한꺼번에** 적용됩니다. 특정 대회 하나만 바꾸고 싶으면 대회 화면에서 "공통 규칙을 쓰는 대회"인지 안내 문구를 먼저 확인하세요.

## 4. 확인 수준
PC 검증입니다(대회 · 국가 어느 쪽에서 고쳐도 같은 값이 읽히는지 재파싱 확인). **게임에서의 효과는 아직 검증하지 않았습니다.** 규칙·상금은 해석 완료 항목과 미해석 항목이 섞여 있으니 [대회 규칙 문서](../07_competitions/04_rules_match_discipline_transfer.md)의 확인 수준을 함께 보세요.
