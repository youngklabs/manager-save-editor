# 그래픽 자료 연동 (Shizuku) 설정

> **접근 경로**: 시작 화면 또는 상단 바의 **Graphics linked / Link graphics (그래픽 자료 연동)** 버튼  
> **지원 버전**: Android (Shizuku 앱 필요)

## 1. 이 기능으로 할 수 있는 것
Android 11 이상에서는 보안 정책으로 일반 앱이 `Android/data/com.netflix.NGP.FootballManagerMobile/files` 폴더에 직접 접근할 수 없습니다. **Shizuku**를 연동하면 MSE가 게임 폴더의 `.fmf` 그래픽 팩(얼굴·로고·유니폼)과 대회 실명화(`changes.txt`) 파일을 직접 읽고 수정할 수 있습니다.

## 2. 화면 구성 안내
![Shizuku Graphics Modal](../../images/00_getting_started/05_shizuku_graphics_modal.png)

| 상태 불빛 | 영어 UI 표기 | 의미 |
|---|---|---|
| 초록 불빛 | **Graphics linked ●** | Shizuku 권한 정상 연결 및 `.fmf` 팩 인식 완료 |
| 회색/경고 | **Link graphics** | Shizuku 미실행 또는 권한 미허용 (일반 세이브 편집은 정상 동작) |

## 3. 단계별 따라하기
### Step 1. Shizuku 설치 및 실행
Google Play 등에서 **Shizuku** 앱을 설치하고 무선 디버깅(Wireless Debugging)으로 Shizuku 서비스를 시작합니다.

### Step 2. MSE에서 그래픽 자료 연동 팝업 열기
MSE 시작 화면 좌측 하단 또는 세이브 화면 상단 바의 **Graphics linked / Link graphics** 버튼을 눌러 연동 상태 창을 엽니다.

### Step 3. 권한 허용 및 팩 인식 확인
권한 요청 팝업에서 **항상 허용**을 누르면 MSE가 게임 폴더 안의 `.fmf` 파일을 자동 스캔해 얼굴(`faces`)·로고(`logos`)·유니폼(`kits`) 팩을 내용 기준으로 자동 구분합니다.

## 4. 인식 규칙 및 주의사항
- **파일 이름·위치 무관**: 게임 폴더 안의 모든 `.fmf`를 내용으로 판별합니다. 같은 종류가 2개 이상이면 가장 큰 팩 1개만 사용하고 나머지는 `"not used"`로 표시됩니다.
- **생성 얼굴 팩**: 구분만 하며 수정 대상에서는 제외됩니다.
- **미연동 시 영향**: Shizuku가 없어도 `.fms` 세이브의 모든 수치·계약·전술·이적 편집은 100% 정상 작동합니다. 다만 얼굴/로고/유니폼 편집과 대회 실명화(`changes.txt`)는 Shizuku 연동이 필요합니다.
