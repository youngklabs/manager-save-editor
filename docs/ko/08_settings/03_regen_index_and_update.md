# 환생 원본 DB 확인 및 앱 업데이트

> **접근 경로**: 좌측 메뉴 › **Settings (설정)** › 아래로 스크롤 (**ABOUT** 카드)  
> **지원 버전**: FMM26 / FMM27

## 1. 이 기능으로 할 수 있는 것
현재 앱에 내장된 **환생 원본 DB (`Regen origin DB`)** 버전과 인물 수(예: `2707 · 136,895 · Bundled`)를 확인하고, 앱 버전 정보 및 Google Play 즉시 업데이트 상태를 점검합니다.

## 2. 화면 구성 안내
![Settings Scrolled About & Add-ons](../../images/08_settings/01_settings_scrolled.png)

| 항목(영어 UI) | 설명 |
|---|---|
| **Version** | 현재 설치된 MSE 앱 버전 확인 |
| **Supported game** | 지원 대상 게임(`Football Manager 27 Mobile`) |
| **Regen origin DB** | 내장된 게임 순정 DB 버전 및 인물 수 (`Bundled` 또는 기기 추출본) |
| **Contact** | 개발자 문의 메일 주소 |

## 3. 환생 예측 동작 방식
- 세이브를 처음 열 때 내장된 순정 게임 DB와 대조해 환생 원본을 자동 매칭합니다.
- 한 번 매칭된 이후에는 세이브(세계)별 기록을 따라가므로 선수의 능력치·이름·생년을 수정해도 환생 원본이 유지됩니다.
- 단, 처음 연 세이브에 이미 환생 선수가 있고 외부 DB 패치를 적용한 상태라면 일부 환생 원본은 찾지 못할 수 있습니다.
