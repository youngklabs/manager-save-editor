# 표 열 편집(⚙) · 영입명단(★) · 영입명단 파일(.lst)

> **접근 경로**: **Players (선수)** › 결과 줄 오른쪽 **⚙**, 표 맨 앞 **★**, 상단 칩 **My shortlist**  
> **지원 버전**: FMM26 / FMM27

## 1. 이 기능으로 할 수 있는 것
- **열 편집(⚙)**: 선수 표에 보일 열을 필터와 같은 분류에서 골라 추가·삭제·순서 변경합니다. 설정은 저장되어 다음에도 유지됩니다.
- **영입명단(★)**: 관심 선수에 별표를 달아 모아 두고, 그 선수들만 따로 봅니다.
- **영입명단 파일(.lst)**: 게임이 쓰는 영입명단 파일을 불러오거나 내보냅니다.

## 2. 표시 항목 편집 (⚙)

![표시 항목 편집 창](../../images/02_players/pc_filter_07_columns_sheet.png)

| 영역 | 설명 |
|---|---|
| 항목 검색 | 이름으로 항목 찾기 |
| 대분류 탭 | **Attributes · Personal · Contract · Career · Positions & Preferred Moves · Status · Rating · Relations** — 필터 추가 창과 같은 분류 |
| 왼쪽 목록 | 분류를 펼쳐 항목을 눌러 **추가** (예: Goalkeeper, Physical, Technical and mental, Hidden and other, Personality …) |
| **Displayed column order** (오른쪽) | 지금 표시 순서. 줄마다 **↑ ↓** 이동, **×** 삭제. 맨 위 **★ Name**은 고정이라 지울 수 없습니다. |
| **Preview** | 완성될 열 머리글 줄 미리보기 |
| **Restore defaults** / **Cancel** / **Apply** | 기본값 복원 / 닫기 / 적용 |

- **기본 열**: ★ · Name · Age · Nationality · Club · Natural · Preferred foot · CA · PA · Current rating · Growth Rating.
- 묶음 항목(예: Technical and mental)을 추가하면 그 안의 세부 능력(Crossing, Passing …)을 열로 고를 수 있습니다.
- Contract 분류의 **우리팀 이적 가능성**도 열로 표시할 수 있습니다(계산값).
- 예) **"유망주 스카우팅용 표"** 만들기: 기본 열에서 `Preferred foot`·`Natural`을 빼고, `Contract expiry`·`Wage`·`PA − CA`·`Consistency`를 추가한 뒤 PA 내림차순 정렬.

> 구단 상세의 **Squad** 탭 열 설정(`squadColumns`)도 같은 설정 파일에 저장됩니다.

## 3. 영입명단 (★)

### 3-1. 담고 빼기
- 표 맨 앞 **★**을 누르면 영입명단에 담기고 별이 채워집니다. 다시 누르면 해제.
- 결과 줄 **Add all current results to shortlist**: 지금 필터 결과 전체를 한꺼번에 담습니다(예: `CA 이상 160` 결과 전부).
- 영입명단은 **세이브(문서)별**로 따로 저장됩니다.

### 3-2. 영입명단 모드
상단의 **My shortlist** 칩을 누르면 **담은 선수만** 보는 모드로 바뀌고, 칩 이름이 **Search results**로 바뀌어 눌러서 되돌아옵니다.

![영입명단 모드(비어 있을 때)](../../images/02_players/pc_filter_08_shortlist_mode.png)

- **일반 검색과 영입명단은 검색어·필터·정렬·스크롤 위치를 각자 따로 보존**합니다. 모드를 오가도 서로 덮어쓰지 않습니다. (영입명단을 처음 열면 조건 없는 빈 필터에서 시작합니다.)
- 영입명단 모드의 결과 줄: **Clear all(전부 비우기)**(담은 선수가 없으면 비활성, 확인창 후 비움) · **Export shortlist**(담은 선수가 없으면 비활성) · **Bulk edit** · **⚙**.
- 영입명단에서 별을 풀면 그 선수가 목록에서 빠지고, **5초 안에 되돌리기**를 누를 수 있습니다.
- **Bulk edit**은 이 모드에서 쓰면 **"일부 선수에게만"** 다중수정을 적용하는 방법이 됩니다(다중수정은 체크박스 선택이 없고 목록 전체가 대상이기 때문). → [다중수정](04_bulk_edit.md)

## 4. 영입명단 파일 (.lst)

### 4-1. 불러오기 (Import shortlist)
1. 일반 검색 모드의 결과 줄에서 **Import shortlist** → 파일 선택.
2. 파일 속 **선수 UID**로 필터에 **`[External shortlist]` 상자**가 만들어집니다.
3. **현재 세이브에 있는 선수만** 결과에 나옵니다. 상자에 "찾은 수 / 빠진 수"가 표시됩니다(같은 UID가 여러 번 나와도 한 명으로 셈).

예) 게임에서 내보낸 영입명단을 다른 세이브에서 열어 "이 세이브에도 있는 선수가 몇 명인지" 확인.

### 4-2. 내보내기 (Export shortlist)
1. 영입명단 모드에서 **Export shortlist**.
2. **파일 이름**을 입력합니다(**영문·숫자**만).
3. **저장 위치 선택**을 눌러 폴더를 고르거나 만듭니다. 기본 시작 위치는 `Documents/Football Manager 27 Mobile/shortlists`입니다.
4. 같은 이름의 파일이 있으면 덮어쓰기를 확인합니다.

저장되는 것은 **현재 세이브에 있는 별표 선수**입니다. 이 파일을 게임에서 불러오는 방식은 FMM 27.1.1에서 게임 확인을 했습니다(자세한 형식은 분석 기록 참고).

## 5. 알아 두기
- 열·영입명단 설정은 세이브를 바꾸지 않습니다. **Save**를 눌러야 하는 것은 값 편집·다중수정 결과뿐입니다.
- 열 설정을 잘못 만졌다면 **Restore defaults**로 기본 열로 돌아갑니다.
