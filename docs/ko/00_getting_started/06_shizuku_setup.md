# 그래픽 연동: Shizuku 설정 (얼굴 · 로고 · 유니폼 · 대회 실명화)

> **접근 경로**: 시작 화면 / 상단 바 **Link graphics** (연동되면 **Graphics linked ●**)  
> **지원 버전**: Android 11 이상 (PC·iOS 불가). **그래픽을 쓰지 않으면 건너뛰어도 됩니다.**

## 1. 왜 필요한가
Android 보안은 일반 앱이 `Android/data/com.netflix.NGP.FootballManagerMobile/files`(게임의 그래픽 `.fmf`가 있는 곳)를 읽지 못하게 합니다. **Shizuku**는 폰 안에서 그 권한을 빌려 주는 앱이며, 내가 허용한 앱만 쓸 수 있습니다.

| 연동하면 | 연동하지 않으면 |
|---|---|
| 얼굴·로고·유니폼이 실제 이미지로 보임, 교체·삭제 가능, 대회 이름 실명화 가능 | 기본 이미지로 표시. **수치·계약·이적·전술 등 `.fms` 편집은 100% 정상** |

## 2. 연동 창
**Link graphics**를 누르면 조건 목록과 안내가 나옵니다.

![그래픽 연동 창](../../images/00_getting_started/05_shizuku_graphics_modal.png)

오른쪽 **Conditions**의 불빛이 모두 켜지면 **Link** 버튼이 활성화됩니다.
| 조건 | 해결 |
|---|---|
| **Android 11 or later** | 지원 기기 확인 |
| **Shizuku app installed** | 스토어에서 `Shizuku` 설치(무료). 항목 옆 **Install**을 누르면 스토어로 이동 |
| **Developer options on** | 설정 › 휴대전화 정보 › 소프트웨어 정보에서 **빌드 번호를 7번** 연속 탭(잠금 해제 요청 시 PIN 입력). 설정 맨 아래에 `개발자 옵션`이 생기면 완료 |
| **Wi-Fi connected** | Wi-Fi에 연결(인터넷이 안 되는 Wi-Fi도 가능) |
| **Wireless debugging on** | 설정 › 개발자 옵션 › **무선 디버깅** 켬. 이 네트워크에서 허용하겠냐고 물으면 **허용** |
| **Shizuku running** | 아래 §3 순서로 시작 |
| **Shizuku access granted to this app** | **Link** 후 Shizuku가 묻는 창에서 **Always allow** |
| **Graphics packs found** | 게임 폴더에 `.fmf` 팩이 있으면 켜짐 |

## 3. Shizuku 시작(무선 디버깅 방식) — 처음 한 번
1. **Shizuku 앱**을 열고 *Start via Wireless debugging*의 **Pairing**을 누릅니다. 개발자 옵션의 무선 디버깅 화면이 열립니다.
2. 무선 디버깅 화면에서 **Pair device with pairing code**를 누르면 **6자리 코드** 창이 뜹니다. **닫지 마세요.**
3. 화면 위에서 아래로 쓸어 **알림창**을 엽니다. Shizuku 알림(예: "Pairing service found" — 문구는 기기마다 다름)이 와 있습니다.
4. 알림의 **입력 칸**에 2번 창의 **6자리 코드**를 입력하고 **Send**.
5. "페어링 성공" 알림이 오면 Shizuku 앱으로 돌아가 **Start**를 누릅니다. "Shizuku is running"이 보이면 끝입니다.

> 코드 창은 화면을 벗어나면 사라질 수 있습니다. **분할 화면·팝업 보기**로 설정과 알림창을 함께 띄우면 편합니다. 코드를 잘못 입력했거나 창이 사라지면 2번을 다시 눌러 새 코드를 받으세요.

## 4. 에디터와 연결
모든 불빛이 켜지면 **Link**를 누르고 Shizuku의 허용 창에서 **Always allow**를 누릅니다. 상태 불빛이 **Graphics linked ●**로 바뀝니다.
- 한 번 연결하면 에디터를 다시 열어도 **Shizuku가 계속 실행 중이면** 연결이 유지됩니다.
- 시작 화면과 세이브 화면 상단 바 모두에서 같은 창을 열 수 있습니다.

## 5. 팩 인식과 분석
창의 **Graphics analysis / Graphics packs found** 영역이 게임 폴더의 `.fmf`를 분석해 **Face pack / Logo pack / Kit pack** 종류를 내용으로 구분합니다.
- 파일 이름·위치는 상관없습니다.
- 같은 종류가 둘 이상이면 가장 큰 팩 하나만 쓰고 나머지는 `fmf files not in use`로 표시합니다. **Use as faces / logos / kits**로 직접 지정하는 버튼이 있는 경우도 있습니다.
- **Generated-face pack**은 에디터가 쓰지 않습니다. 종류를 알 수 없으면 `Kind unknown`입니다.
- 팩이 없다면 창의 **Download graphics packs (link)** 로 받을 수 있습니다.

## 6. 폰을 재시작하면
폰을 다시 켜면 **Shizuku가 멈춥니다.** Wi-Fi에 연결하고 Shizuku 앱에서 **Start**만 누르면 됩니다. 페어링과 에디터 허용을 다시 할 필요는 없습니다. Shizuku가 한 번 시작된 뒤에는 무선 디버깅을 꺼도 계속 동작하지만, 다른 Wi-Fi로 바꾸면 무선 디버깅을 다시 켜야 할 수 있습니다.

## 7. 문제 해결
[FAQ](../10_faq/01_common_errors.md)의 "Graphics linked가 안 떠요"를 보세요. 확인 수준: 폰 실기에서 연동 · 읽기 · 교체 · 삭제를 사용해 본 절차이며 기종에 따라 화면 문구가 다를 수 있습니다.
