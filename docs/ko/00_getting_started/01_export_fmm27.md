# FMM27에서 세이브 내보내기

> **접근 경로**: FMM27 게임 내 메뉴 › **Options (옵션)** › **Save / Load (저장/불러오기)** › **Export Save (세이브 내보내기)**  
> **지원 버전**: FMM26 / FMM27  |  **권장 준비**: 내보내기 전 게임 내 일반 저장 완료

## 1. 이 기능으로 할 수 있는 것
Football Manager 27 Mobile(FMM27)의 세이브는 기본적으로 게임 내부 저장소에 격리되어 있어 외부 앱이 직접 읽을 수 없습니다. 게임의 **Export Save (세이브 내보내기)** 기능을 사용해 기기의 공유 문서 폴더(`Documents/Sports Interactive/Football Manager 27 Mobile/normal/games/`)로 `.fms` 파일을 추출해야 Manager Save Editor(MSE)에서 열 수 있습니다.

## 2. 화면 구성 안내
| 단계 | 게임 화면 버튼(영어 UI) | 설명 |
|---|---|---|
| ① | **Options** (상단 톱니바퀴/메뉴) | 게임 설정 및 저장 관리 메뉴 진입 |
| ② | **Export Save** | 현재 진행 중인 세이브를 기기 공용 폴더로 추출 |
| ③ | 폴더 이름 입력창 | 내보낼 세이브가 저장될 하위 폴더명 지정 |

## 3. 단계별 따라하기
### Step 1. FMM27 옵션 메뉴 열기
게임 진행 화면에서 우측 상단 메뉴를 열어 **Options (옵션)** 화면으로 이동합니다.

![FMM27 Options Menu](../../images/00_getting_started/00_fmm27_options_menu.png)

### Step 2. 저장된 게임 목록 확인
기존 저장 슬롯을 확인하거나 현재 진행 중인 세이브를 먼저 저장해 최신 상태로 맞춥니다.

![FMM27 Saved Games](../../images/00_getting_started/00_fmm27_saved_games.png)

### Step 3. Export Save 실행 및 폴더명 지정
**Export Save (세이브 내보내기)**를 눌러 내보낼 폴더 이름(예: `my_save_edit`)을 입력하고 확인을 누릅니다.

![FMM27 Export Save](../../images/00_getting_started/00_fmm27_export_save.png)

## 4. 저장 위치 및 파일 구조
- 기본 경로: `내장 메모리 / Documents / Sports Interactive / Football Manager 27 Mobile / normal / games / [지정한 폴더명] / *.fms`
- 기기나 버전에 따라 `normal/` 단계 없이 `Documents / Football Manager 27 Mobile / games / ...`에 생성될 수 있습니다.

## 5. 실전 활용 팁 & 주의사항
- **원본 백업 필수**: MSE에서 **Save (저장)**를 누르면 열어 온 `.fms` 파일에 직접 덮어씁니다. 내보낸 `.fms` 파일을 다른 폴더에 한 부 복사해 두면 문제가 생겨도 언제든 복구할 수 있습니다.
- 내보내기가 끝난 뒤에는 FMM27 앱을 백그라운드로 내리거나 완전히 종료해 두는 것이 안전합니다.
