# 선수 세부 필터 (8대 분류 · AND/OR 조건)

> **접근 경로**: **Players (선수)** › 좌측 **FILTERS** › **Add filter (필터 추가)** / **Add condition (조건 상자 추가)**  
> **지원 버전**: FMM26 / FMM27

## 1. 이 기능으로 할 수 있는 것
능력치, 나이, 포지션, 계약 만료, 이적료/주급, 국적, 부상/불만 상태, 레이팅, 환생 여부 등 **8대 분류**의 방대한 조건을 자유롭게 조합해 유망주·FA·특정 포지션 선수만 정확하게 추려냅니다.

## 2. 8대 분류 필터 구성
| 분류(영어 UI) | 주요 필터 예시 |
|---|---|
| **Attributes** | CA, PA, PA−CA, 개별 기술/정신/신체/GK/히든/성격 능력치 |
| **Personal** | 나이, 국적, 이중국적, 환생 여부, 환생 원본, 명성, 주발 |
| **Contract** | 소속 구단, 리그, 계약 만료일, 주급, 바이아웃, 임대 여부 |
| **Career** | 통산 출장, 득점, 대표팀 출장/득점 등 |
| **Positions & Preferred Moves** | 포지션 숙련도(ST/AML/DM 등), 보유 선호플레이(PPM) |
| **Status** | 컨디션, 사기, 부상 여부, 불만 여부, 정지/경고 여부 |
| **Rating** | 현재 레이팅, 성장 레이팅, 포지션별 점수 |
| **Relations** | 선호 구단/인물, 혐오 구단/인물 |

## 3. 단계별 따라하기
### Step 1. Add filter로 조건 선택
좌측 **FILTERS** 상자 안의 **Add filter**를 누르면 8대 분류 필터 선택 팝업이 열립니다. 상단 검색창(`Search filter fields`)으로 원하는 항목을 바로 찾을 수도 있습니다.

![Add Filter 8 Categories Modal](../../images/02_players/02_filter_add_modal.png)

### Step 2. AND 조건과 OR 조건 상자 조합
- **같은 상자 안에 추가**된 필터들은 모두 만족해야 하는 **AND 조건**으로 묶입니다. (예: `Age <= 20` AND `PA >= 160`)
- 아래 **Add condition** 버튼을 누르면 새로운 조건 상자가 생기며, 상자끼리는 **OR 조건**으로 동작합니다. (예: `[잉글랜드 국적 AND PA>=150]` OR `[스페인 국적 AND PA>=150]`)

![AND/OR Condition Boxes](../../images/02_players/02_filter_and_or_box.png)

### Step 3. 필터 초기화
개별 조건을 지우거나 상자 우측 상단의 **Remove condition**, 또는 전체 상단의 **Clear all**을 눌러 모든 조건을 한 번에 초기화할 수 있습니다.

## 4. 주의사항
- 세이브에 따라 데이터가 없는 일부 항목은 읽기 실패 시 `없음`으로 단정하지 않고 미확인(비활성) 상태로 안전하게 표시됩니다.
