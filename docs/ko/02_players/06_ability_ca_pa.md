# 능력치 · CA/PA · 필드/GK 전환 편집

> **접근 경로**: 선수 상세 › **Attributes (능력)** 탭  
> **지원 버전**: FMM26 / FMM27

## 1. 이 기능으로 할 수 있는 것
선수의 현재 능력치(**CA**, 1~200), 잠재 능력치(**PA**, 1~200), 그리고 세이브에 저장된 기술·정신·신체·골키퍼·히든·성격 능력치를 개별적으로 정밀 편집합니다.

## 2. 화면 구성 안내
![Player Attributes Tab](../../images/02_players/03_player_ability.png)

| 카드(영어 UI) | 범위 / 특징 |
|---|---|
| **ABILITY (1–200)** | `Current ability (CA)` / `Potential ability (PA)` 직접 편집 |
| **Technical / Mental / Physical** | 각 세부 능력치 `-` / `+` 또는 직접 숫자 입력 |
| **Goalkeeper** | 상단 **Goalkeeper** 토글을 켜면 GK 전용 능력치 요약과 카드 확인 |
| **Hidden / Personality** | 꾸준함, 큰 경기 활약, 부상 빈도, 야망, 프로의식 등 히든 능력치 편집 |

## 3. 단계별 따라하기
### Step 1. CA / PA 수정
**ABILITY (1–200)** 카드에서 **Current ability (CA)**와 **Potential ability (PA)** 값을 조정합니다.

### Step 2. 필드 / 골키퍼 보기 전환
골키퍼 선수를 편집할 때는 상단 **Outfield / Goalkeeper** 토글에서 **Goalkeeper**를 눌러 골키퍼 핵심 능력치(공중볼 처리, 핸들링, 반사신경, 일대일 방어 등)를 상단 요약에서 바로 확인합니다.

![Goalkeeper View Toggle](../../images/02_players/06_ability_gk_view.png)

### Step 3. 인게임 표시값 대조
능력치를 바꾼 뒤 저장하고 FMM27에서 불러오면 게임 내 프로필 화면에 반영된 능력치를 확인할 수 있습니다.

![FMM27 In-Game Player Profile](../../images/02_players/03_fmm27_player_profile.png)

## 4. 입력 규칙 및 주의사항
- **`*` 표시 능력치**: `*`가 붙은 항목은 인게임에서 CA 비율에 따라 표시값이 함께 달라집니다.
- **표시 방식 설정**: **Settings › Intrinsic attribute display**에서 `1~20` 표시와 원시 내부값 표시를 전환할 수 있습니다.
- 선택한 저장 필드 외의 다른 능력치를 역탐색으로 자동 변경하지 않으며, 상단 인게임 표시값만 공식에 따라 자동 재계산됩니다.
