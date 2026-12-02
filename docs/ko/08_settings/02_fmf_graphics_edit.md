# 얼굴 · 로고 · 유니폼 FMF 그래픽 교체 및 삭제

> **접근 경로**: Shizuku 연동 ON 상태 › 선수 **Personal** 탭(얼굴) · 구단 **Info** 탭(로고) · 구단 **Colours · Kits** 탭(유니폼)  
> **지원 버전**: Android (Shizuku 연동 필수)

## 1. 이 기능으로 할 수 있는 것
게임 폴더의 `.fmf` 그래픽 팩(`faces`, `logos`, `kits`)을 Shizuku로 읽어 에디터 화면에 실제 이미지를 표시하고, 기기에 저장된 새 PNG 이미지로 **직접 교체(Add / Edit)**하거나 기존 이미지를 **삭제(Delete)**해 게임 기본 이미지로 되돌릴 수 있습니다.

## 2. 단계별 따라하기
### Step 1. Shizuku 그래픽 연동 확인
상단 바에 초록색 **Graphics linked ●** 표시가 켜져 있는지 확인합니다.

![Shizuku Linked Status](../../images/00_getting_started/05_shizuku_graphics_modal.png)

### Step 2. 대상 화면에서 이미지 교체 또는 삭제
선수 **Personal** 탭(얼굴), 구단 **Info** 탭(로고), 또는 구단 **Colours · Kits** 탭(유니폼)을 엽니다.

![Club Kits Graphics Edit](../../images/04_clubs/04_club_kits.png)

- **Add / Edit**: 기기 갤러리/파일에서 새 PNG 이미지를 선택해 교체 예약
- **Delete**: 현재 적용된 커스텀 이미지를 제거해 게임 내장/기본 이미지가 나오도록 설정

### Step 3. 일괄 적용 및 스킨 캐시 정리
그래픽 변경 사항이 쌓이면 화면 하단 배너에서 일괄 적용을 실행합니다. 삭제가 포함된 경우 FMM27 게임이 종료된 상태라면 스킨 캐시(`.skc`) 정리를 함께 실행해 재실행 시 즉시 반영됩니다.

## 3. 주의사항
- 그래픽 적용 전 **FMM27 게임 앱이 완전히 종료**되어 있어야 스킨 캐시 정리와 `.fmf` 기록이 충돌 없이 완료됩니다.
- 구조를 확신할 수 없는 비표준 `.fmf` 팩은 안전을 위해 읽기 전용으로 열리며 수정되지 않습니다.
- 환생 선수는 게임이 자체 생성 얼굴을 사용하므로 `.fmf` 얼굴 사진 교체가 적용되지 않습니다.
