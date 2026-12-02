# 용어 사전 (CA/PA · UID · 내부값 · 환생)

> **지원 버전**: FMM26 / FMM27

| 용어 | 영어 표기 | 설명 |
|---|---|---|
| **현재 능력치 (CA)** | Current Ability | 선수의 현재 종합 기량 (`1~200`). 개별 능력치의 총합 균형과 연동됩니다. |
| **잠재 능력치 (PA)** | Potential Ability | 선수가 성장할 수 있는 최대 상한선 (`1~200`). |
| **게임식 성장** | Engine Growth | 목표 CA에 맞춰 FMM 게임 엔진의 실제 분배 규칙과 포지션 가중치로 능력치를 자연스럽게 키우는 기능. |
| **내부값 vs 1~20** | Intrinsic Attribute Display | 세이브 파일에는 능력치가 원시 내부 정수로 저장됩니다. **Settings**에서 게임처럼 `1~20`으로 볼지 원시값으로 볼지 선택할 수 있습니다. |
| **UID** | Unique ID | 게임 전체 데이터베이스에서 인물·구단·대회·경기장을 고유하게 식별하는 번호 (얼굴·로고·유니폼 그래픽 매칭 키로도 사용). |
| **선호플레이 (PPM)** | Preferred Moves | 경기 중 선수가 자주 구사하는 플레이 성향 (예: 스루패스 시도, 감아차기, 오프사이드 트랩 깨기). |
| **환생 (Regen)** | Regen / Newgen | 기존 선수가 은퇴한 뒤 게임이 새로 생성하는 유망주. MSE는 내장 순정 DB와 대조해 **환생 원본(Regen origin)**을 추적합니다. |
| **Shizuku** | Shizuku | 루팅 없이 Android `Android/data` 폴더에 안전하게 접근할 수 있게 해 주는 권한 중계 도구 (FMF 그래픽·`changes.txt` 실명화에 사용). |
| **FMF 팩** | `.fmf` Graphics Pack | FMM에서 얼굴(`faces`), 로고(`logos`), 유니폼(`kits`) 이미지를 묶어 저장하는 압축 아카이브 형식. |
| **SAF** | Storage Access Framework | Android의 표준 문서 선택기. MSE가 기기 저장소의 `.fms` 세이브 파일을 안전하게 열고 저장할 때 사용합니다. |
