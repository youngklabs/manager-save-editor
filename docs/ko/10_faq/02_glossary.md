# 용어 사전 (CA/PA · UID · 내부값 · 환생)

> **지원 버전**: FMM26 / FMM27

| 용어 | 영어 표기 | 설명 |
|---|---|---|
| **현재 능력치 (CA)** | Current Ability | 선수의 현재 종합 기량 (`1~200`). 개별 능력치의 총합 균형과 연동됩니다. |
| **잠재 능력치 (PA)** | Potential Ability | 선수가 성장할 수 있는 최대 상한선 (`1~200`). |
| **게임식 성장** | Engine Growth | 목표 CA에 맞춰 FMM 게임 엔진의 실제 분배 규칙과 포지션 가중치로 능력치를 자연스럽게 키우는 기능. |
| **내부값 vs 1~20** | Intrinsic Attribute Display | 성격 등 일부 항목은 세이브에 원시 내부 정수(−128~127)로 저장됩니다. **Settings**에서 `1~20` 환산 표시와 원시값 표시 중 고릅니다. 일반 능력치(기술·신체·멘탈)는 게임식 1~20으로 보입니다. |
| **UID** | Unique ID | 게임 전체 데이터베이스에서 인물·구단·대회·경기장을 고유하게 식별하는 번호 (얼굴·로고·유니폼 그래픽 매칭 키로도 사용). |
| **선호플레이 (PPM)** | Preferred Moves | 경기 중 선수가 자주 구사하는 플레이 성향 (예: 스루패스 시도, 감아차기, 오프사이드 트랩 깨기). |
| **환생 (Regen)** | Regen / Newgen | 기존 선수가 은퇴한 뒤 게임이 새로 생성하는 유망주. MSE는 내장 순정 DB와 대조해 **환생 원본(Regen origin)**을 추적합니다. |
| **Shizuku** | Shizuku | 루팅 없이 Android `Android/data` 폴더에 안전하게 접근할 수 있게 해 주는 권한 중계 도구 (FMF 그래픽·`changes.txt` 실명화에 사용). |
| **FMF 팩** | `.fmf` Graphics Pack | FMM에서 얼굴(`faces`), 로고(`logos`), 유니폼(`kits`) 이미지를 묶어 저장하는 압축 아카이브 형식. |
| **SAF** | Storage Access Framework | Android의 표준 문서 선택기. MSE가 기기 저장소의 `.fms` 세이브 파일을 안전하게 열고 저장할 때 사용합니다. |
| **변경 목록** | Changes | 저장 전에 쌓이는 수정 내역. 상단 **Save**의 숫자 배지로 건수를 보고 **Review changes**로 확인, **Reset**으로 되돌림 |
| **Save to original** | Save to original | 열어 온 `.fms` 원본 파일에 직접 저장하는 버튼 |
| **슬롯** | Slot | 게임 안 저장 칸. 가져오기를 하면 **새 슬롯**이 만들어짐 |
| **Person ID · UID** | Person ID / UID | Person ID는 세이브 안 인물 번호, UID는 게임 전체 인물 값. **서로 다른 값**이라 바꿔 쓰지 않음 |
| **환생 원본** | Regen origin | 환생 선수가 슬롯을 물려받은 원래 인물. 세이브별 기록을 따라감 |
| **스킨 캐시** | Skin cache (.skc) | 게임이 만든 그래픽 캐시. 그래픽 삭제·교체 후 정리해야 새 모습이 나옴 |
| **changes.txt** | changes.txt | 게임 폴더의 이름 변경 목록. 대회·밀란/인테르 실명화에 사용 |
| **통칭** | Common name | 게임에서 이름 대신 표시되는 이름 칸(한글화 방식 1에서 채움) |
| **View scope** | View scope | 구단 목록에서 하위팀·여자 구단 표시 여부 |
| **Tier** | Tier | 리그 단계(1부 = Tier 1). 대회 규칙의 이적 창·FFP가 등급별로 나뉨 |
| **FFP** | Financial Fair Play | 재정 건전성 규정. 평가 기간 · 허용 적자 · 위반 제재(승점 삭감 · 벌금 · 이적 금지) |
