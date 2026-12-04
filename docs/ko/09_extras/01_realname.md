# 실명화 (Real names): 구단 · 인물 · 대회 · 경기장

> **접근 경로**: **Settings** › 아래로 스크롤 › **ADD-ONS** › **Real names › Open**  
> **지원 버전**: FMM27 (사전은 게임 27.1.0용 내장) · 작업 폴더가 있는 앱 버전에서 사용

## 1. 무엇을 하나
라이선스 때문에 **가상 이름**(예: `Casciavit Milano`)으로 들어 있는 구단·인물·대회·경기장 이름을 **실제 이름**으로 바꿉니다. 변경 전 값은 기록돼 **Restore**로 되돌릴 수 있습니다. 설정 화면의 설명은 "Replaces the fictional club, person, competition and stadium names with real names…"입니다.

## 2. 창 구성
![Real names 창](../../images/09_extras/01_realname_modal.png)

| 영역 | 내용 |
|---|---|
| 맨 위 | 설명 · `Dictionary: built in, for game 27.1.0` (앱에 내장된 사전) |
| **Language** | **Auto (save language)**(세이브의 언어를 따름) · **Korean** · **English** — 실명을 어느 언어로 쓸지 |
| **Apply to** | **Club · People · Competition · Stadium** 켜기/끄기(하나 이상 켜야 함) |
| **Options** | **Skip names that were already changed**(이미 바뀐 이름 건너뛰기) · **Reset the skin cache after applying**(게임이 닫혀 있을 때만) |
| **changes.txt** | 상태 표시(예: `exists · 461 lines written by the editor · 5 other lines`) |
| **Preview** | `Tap to view`로 펼치면 실제로 어떤 이름이 어떻게 바뀌는지 목록 |
| 버튼 | **Close** · **Restore** · **Apply real names** |

## 3. 대상별로 어떻게 적용되나
| 대상 | 적용 방식 |
|---|---|
| **Club · People · Stadium** | **세이브(`.fms`)에 직접 적용**. 상단 **Save**로 저장 |
| **Competition** | 세이브가 아니라 게임 폴더의 **`changes.txt`** 에 기록. **Graphics link(Shizuku)가 켜져 있어야** 사용 가능(꺼져 있으면 "Competitions cannot be used while the graphics link is off." 안내) |
| **밀란·인테르** | 게임이 이 두 구단의 이름을 **되돌려 버리므로** 세이브 적용이 소용없고, `changes.txt`로 처리됨 — 그래서 연동이 꺼진 상태에서는 바뀌지 않음 |

## 4. Options 자세히
- **Skip names that were already changed**(기본 켬): 게임의 **원래 이름 그대로인 칸만** 바꿔서, **내가 직접 고친 이름**을 보호합니다. `changes.txt`에 이미 있는 줄도 건너뜁니다.
- 끄면: 내가 고친 이름과 이미 실명인 이름까지 **전부 사전 값으로 덮어씁니다**(같은 `changes.txt` 줄을 지우고 다시 씁니다).
- **Reset the skin cache after applying**: 적용 뒤 게임의 스킨 캐시를 비워 새 이름이 바로 보이게 합니다. **게임이 종료된 상태에서만** 가능합니다.

## 5. 따라 하기
### Step 1. 백업
**실행하면 세이브 파일에 직접 적용됩니다.** 원본 `.fms`를 먼저 복사해 두세요. 규칙으로 음역한 이름은 정확도가 떨어질 수 있다는 안내가 창에 있습니다.

### Step 2. 열기 → 대상·옵션 선택 → Preview
**Settings › ADD-ONS › Real names › Open**. 대상 토글을 정하고 **Preview**로 변경 예정 이름을 확인합니다. 옵션을 바꾸면 미리보기가 다시 계산됩니다(수 초).

### Step 3. Apply real names
누르면 진행 표시(`Reading the save` → `Writing names` → `Saving to the save file` → `Reopening the saved file` …)가 나옵니다. **끝날 때까지 앱을 닫지 마세요.**
- 바꿀 것이 없으면 "Save: nothing to change (already real names, or skipped because of the options)."
- 이미 적용된 세이브면 "The save has already been changed."

### Step 4. 게임에서 확인
- 세이브는 평소처럼 [가져오기](../00_getting_started/05_import_fmm27.md).
- 대회·밀란/인테르 이름은 `changes.txt`로 처리되므로 **게임을 완전히 종료했다가 다시 실행**하면 적용됩니다("the first start takes a long time while the skin cache is rebuilt" — 첫 실행은 캐시를 다시 만드느라 오래 걸림).

## 6. 되돌리기와 정리
| 버튼 | 동작 |
|---|---|
| **Restore** | 적용 전 값으로 복원(이력 기반) |
| **Clean up changes.txt** | 에디터가 쓴 `changes.txt` 줄을 정리 |
| **Repair** | 상태가 어긋났을 때(예: `changes.txt` 불일치) 바로잡기 |

## 7. 예시
| 하고 싶은 일 | 방법 |
|---|---|
| **구단·선수만 실명화** | Apply to에서 Club · People만 켬 |
| 내가 고친 이름 유지 | Skip names that were already changed 켬(기본) |
| 대회 이름도 실명화 | Graphics link 연동 후 Competition 켬 |
| 영어 실명으로 | Language **English** |

## 8. 확인 수준
구단·경기장·인물 적용과 `changes.txt` 기록은 폰에서 시험했습니다. **게임이 대회·수상 이름을 되돌리는 경우가 있으며**(밀란·인테르 포함), 사전 음역의 정확도는 100%가 아닙니다. 모든 기종·게임 버전에서 검증한 것은 아닙니다.
