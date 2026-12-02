# 수정본을 FMM27로 다시 불러오기

> **접근 경로**: FMM27 메인/옵션 메뉴 › **Load Game / Import Save (세이브 가져오기)**  
> **지원 버전**: FMM26 / FMM27

## 1. 이 기능으로 할 수 있는 것
MSE에서 저장을 마친 `.fms` 파일을 FMM27 게임 안으로 다시 들여와 실제 플레이에 반영합니다.

## 2. 단계별 따라하기
### Step 1. FMM27에서 Import Save 메뉴 열기
FMM27을 실행하고 저장/불러오기 메뉴에서 **Import Save (세이브 가져오기)**를 선택합니다.

![FMM27 Saved Games](../../images/00_getting_started/00_fmm27_saved_games.png)

### Step 2. 수정한 세이브 폴더 선택
MSE에서 수정·저장한 폴더(예: 내보냈던 폴더명)를 선택해 가져오기를 실행합니다.

![FMM27 Import Save](../../images/00_getting_started/04_fmm27_import_save.png)

### Step 3. 새로 생성된 슬롯에서 게임 불러오기
가져오기가 완료되면 **Saved Games (저장된 게임)** 목록에 새 슬롯이 생성됩니다. 반드시 **가장 최근에 가져온 새 슬롯**을 선택해 로드한 뒤, 수정한 선수 능력치나 구단 예산이 정상 반영되었는지 확인합니다.

![FMM27 Player Profile Verification](../../images/02_players/03_fmm27_player_profile.png)

## 3. 주의사항 (가장 흔한 실수!)
- **기존 슬롯이 아닌 새 슬롯을 열어야 합니다**: FMM27은 같은 폴더를 다시 가져와도 기존 슬롯에 덮어쓰지 않고 **새로운 슬롯 카드**를 만듭니다. 예전 슬롯을 열면 수정 전 데이터가 그대로 보이니 날짜/슬롯 순서를 꼭 확인하세요.
- 그래픽(`.fmf`)이나 대회 실명화(`changes.txt`)를 수정했다면 게임을 완전히 종료했다가 다시 실행해야 스킨·DB 변경이 반영됩니다.
