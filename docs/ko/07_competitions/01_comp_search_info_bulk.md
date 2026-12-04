# 대회: 목록 · 검색 · 필터 · 다중수정 · Info 탭 · 선수/구단 탭

> **접근 경로**: 좌측 메뉴 **Competition (대회)**  
> **지원 버전**: FMM26 / FMM27

## 1. 대회 목록
![대회 목록](../../images/07_competitions/pc_list_comps.png)

- 왼쪽: **Search competitions**(이름·약칭·코드), **FILTERS**. 오른쪽: `Result 1,701 competitions`. 열 제목을 눌러 정렬(그림: 구단 수 내림차순).
- 기본 열: **Competition**(여자 대회에는 `[Women]` 표시) · **Kind** · **Nation** · **Reputation** · **Clubs** · **Avg CA / Avg PA / Avg rating**.
- 오른쪽 위: **Bulk edit**(결과가 1개 이상일 때) · ⚙(열 설정).

### 필터
![대회 필터 항목](../../images/07_competitions/pc_filter_ent_comps_picker.png)

대회 종류 · 국가 · 대륙 · 명성 · 구단 수 · 평균 능력 · 규칙 값 등을 조건으로 쓸 수 있습니다(조합 규칙은 [필터 AND/OR](../02_players/02_filter_and_or.md)).
| 하고 싶은 일 | 방법 |
|---|---|
| 한 나라의 1부 리그만 | 국가 같음 + 종류 같음 `Top division` |
| 명성이 높은 대회 | 대회 명성 이상 `150` |
| 구단 수가 많은 대회 | 열 제목 `Clubs` 정렬 |

## 2. 대회 다중수정
![대회 다중수정](../../images/07_competitions/pc_bulk_ent_comps.png)

`적용 대상 · 현재 목록 전체 N개 대회`. 빈 상태 안내 `Add items to edit.` 항목을 **두 단계**로 고릅니다: 항목 선택 → 값 설정. 미리보기에는 `변경 예정 n건`과 대회별 `이름 · 항목 / 이전 → 이후`가 나오고, 바뀌는 대회가 없으면 "변경되는 대회가 없습니다."

| 수정 항목 | 방식 |
|---|---|
| 규칙 › **VAR(비디오 판독)** | 사용 / 미사용 |
| 규칙 › **교체 인원 규정** | 규정 선택 |
| 규칙 › **승리 승점 / 무승부 승점** | 지정 · 증감 |
| 규모 › **대회 명성** | 지정 · 증감 (0~200) |

- 해당 규칙이 **없는 대회는 건너뜁니다**.
- 적용 = 저장입니다(선수 다중수정과 같은 흐름).
- **예시**: 전 세계 모든 리그의 VAR을 끄려면 목록 전체(필터 없음) → VAR `미사용`. 한 나라 리그만 승점 체계 변경은 국가 필터 후 `승리 승점 = 2`.

## 3. 대회 상세 머리
트로피 아이콘 · 대회 이름 · 부제(`약칭 · 코드 · 종류 · 국가 · 성별 · Competition # 번호`). 탭: **Info · Clubs (n) · Players (n) · Rules · Prize money · Season** (데이터가 없는 대회는 Rules · Prize money · Season 중 일부가 없음).

## 4. Info 탭
![대회 Info 탭](../../images/07_competitions/pc_comp_info.png)

| 카드 | 항목 | 편집 |
|---|---|---|
| **BASIC INFO** | Name · Abbreviation · Code · **Kind**(`Top division` 등) · Women's competition · Nation · **Confederation** · Parent competition · **Video review (VAR) default** · Competition colour 1/2 | **읽기 전용**(이름·약칭·코드 편집은 미지원) |
| **REPUTATION · LEVEL** | **Competition reputation** `[− 189 +]`(0~200) · Division level(`Tier 1`) | 명성만 편집 |
| **LAST SEASON 2025/26 TABLE** | Position 1~3 구단 | 읽기 |
| **LEAGUE PYRAMID** | 같은 나라 리그 단계 목록(`Tier 1 프리미어 리그 20◀`, Tier 2 챔피언십 24 …). 오른쪽 숫자 = 구단 수, ◀ = 지금 보는 대회 | 읽기 |
| 진출 구단 | 구단 · 연도 · 진입 라운드 번호(최대 200줄) | 읽기(진출 목록이 있는 대회만) |

**대회 명성**은 대회의 위상 값으로 목록 정렬·다중수정에 쓰입니다. 게임 안에서의 구체적 효과는 확인하지 않았습니다.

## 5. Clubs 탭
![대회 Clubs 탭](../../images/07_competitions/pc_comp_clubs_view.png)

소속 구단 표(Club · Type · Nation · Reputation · Players · Stadium). 오른쪽 위 초록 **Club swap** 버튼 → [구단 교환](02_club_swap.md).

## 6. Players 탭
소속 구단 선수 전체를 한 표로 보여 줍니다(예: 프리미어 리그 756명). 열 선택·정렬이 되고 이름을 누르면 선수 상세로 갑니다.

## 7. 확인 수준
조회·다중수정·명성 편집은 PC 검증이며 게임 검증은 없습니다.
