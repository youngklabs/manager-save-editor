from pathlib import Path
from html import escape
import json
import math

root = Path(__file__).resolve().parent

T = {
    'ko': {
        'nav': ['MSE 소개', '주요 사용법', '업데이트 정보', '공지사항', '개인정보처리방침'],
        'guide': '사용법 보기',
        'download': 'Google Play에서 다운로드',
        'qr': 'QR 스캔으로 설치',
        'wiki_title': '주요 사용법',
        'updates': '업데이트 정보',
        'updates_sub': '새 버전이 배포될 때마다 변경사항을 이곳에 기록합니다.',
        'footer': '비공식 앱입니다. 게임 제작사 및 배급사와 관계가 없습니다.',
        'contact': '문의',
        'notices_sub': '서비스 소식과 업데이트 안내를 전합니다. 앱 시작 화면의 공지도 이곳과 같은 내용입니다.',
        'notices_empty': '등록된 공지가 없습니다.',
        'notices_error': '공지를 불러오지 못했습니다. 잠시 후 다시 시도해 주세요.',
        'notices_loading': '공지를 불러오는 중입니다…',
        'notices_no': '번호',
        'notices_title': '제목',
        'notices_date': '게시일',
        'notices_page': '페이지',
    },
    'en': {
        'nav': ['About MSE', 'User guide', 'Updates', 'Notices', 'Privacy policy'],
        'guide': 'View the guide',
        'download': 'Get it on Google Play',
        'qr': 'Scan to install',
        'wiki_title': 'User guide',
        'updates': 'Updates',
        'updates_sub': 'Changes for each new release will be recorded here.',
        'footer': 'An unofficial app, not affiliated with the game’s developer or publisher.',
        'contact': 'Contact',
        'notices_sub': 'News and update announcements. The notices shown when the app starts are the same as these.',
        'notices_empty': 'There are no notices yet.',
        'notices_error': 'Could not load the notices. Please try again later.',
        'notices_loading': 'Loading notices…',
        'notices_no': 'No.',
        'notices_title': 'Title',
        'notices_date': 'Posted',
        'notices_page': 'Page',
    },
}

PLAY_URL = 'https://play.google.com/store/apps/details?id=com.mse.app'

REL = {
    'ko': [{
        'v': '1.1.1',
        'date': '2026-12-05',
        'intro': '1.1.0 이후 바뀐 내용입니다. Google Play 정식 출시 후 첫 업데이트입니다.',
        'groups': [
            ('새 기능 · 개선', [
                ('제안 추가 2단계 · 저장대기 제안', '새 제안을 제안 정보 → 선수 계약 협상 두 단계로 입력합니다(구단 협의 중은 바로 추가). 저장 전 신규 제안은 [저장대기 제안 보기]로 모아 보고, 기존 제안 상세와 같은 3열(제안 정보·선수 계약 협상·협상 전망)에서 바로 수정하거나 추가를 취소할 수 있습니다.'),
                ('합류 시점 필터', '제안 목록에 [합류 시점] 필터를 추가했습니다. 즉시·시즌 종료 시·다음 이적시장 개방일·지정일(미래)을 구분해 조회하며, 완전 이적 입력 때 합류 시점을 고를 수 있습니다.'),
                ('구단 · 유니폼 색상 선택 팝업', '구단 6색과 유니폼 색상을 색상 선택 팝업에서 직접 골라 수정할 수 있습니다. 색을 코드로 입력하거나 원래 색으로 되돌릴 수 있습니다.'),
                ('영입명단 내보내기 · 불러오기 오류 수정', '영입명단(.lst)을 내보낼 때 파일 이름을 입력한 뒤 폴더 선택기가 열리고 게임의 shortlists 폴더에서 시작합니다. 같은 이름은 덮어쓰기 확인 후 저장하며 저장 뒤 내용을 다시 대조합니다. 외부 명단은 현재 세이브에서 찾은 선수 수와 빠진 수를 다시 계산해 보여 줍니다. 게임에서 내보낸 명단을 불러오는 것까지 확인했습니다.'),
                ('한국어 구단명 약칭화', '실명화 한국어 사전의 구단 정식명 5,329개를 FC 바르셀로나·레알 마드리드 CF·아틀레티코 데 마드리드처럼 자연스러운 약칭으로 정리했습니다.'),
            ]),
            ('오류 수정', [
                ('대회 규칙 저장 후 게임에서 불러오지 못하던 문제', '대회 규칙을 수정해 저장한 세이브가 게임에서 불러오기 오류(Unable to load saved data)로 열리지 않던 문제를 고쳤습니다. 저장 시 대회 데이터 색인을 함께 갱신하고, 저장 전에 일치 여부를 검사해 어긋나면 저장을 막습니다. 게임 27.1.1에서 수정본 로드를 확인했습니다.'),
                ('여러 대회 동시 수정 충돌 및 속도', '여러 대회의 진행 정보를 한꺼번에 수정할 때 충돌하던 문제를 고치고, 대회 규칙을 대량으로 저장할 때 걸리던 시간을 크게 줄였습니다.'),
                ('저장 메모리 효율화', '세이브를 저장할 때 80MB급 파일을 메모리에 여러 벌 들고 있지 않고 임시 파일로 바로 기록해 내보냅니다. 저장 중 최대 메모리 사용량이 줄어 메모리가 적은 기기에서 저장 중 앱이 멈출 가능성을 낮췄습니다.'),
                ('실명화 판정 · 원복 버튼', '한글 통칭이 몇 명 섞인 영문 세이브를 한글화 세이브로 잘못 판단하던 문제와, 되돌릴 내용이 없는데 [원복]이 보이던 문제를 고쳤습니다. 세이브 이력 없이 changes.txt에 에디터 줄만 남은 경우를 위한 [changes.txt 정리]를 추가했습니다.'),
                ('전술 대형 좌표 미반영', '전술 대형을 편집해도 좌표가 세이브에 제대로 반영되지 않던 문제를 고쳤습니다.'),
            ]),
        ],
    }, {
        'v': '1.1.0',
        'date': '2026-12-03',
        'intro': '1.0.1 이후 바뀐 내용입니다.',
        'groups': [
            ('새 기능', [
                ('제안 메뉴 신설 및 협상 전망', '진행 중인 이적·임대 제안과 합의된 미래 이적을 한곳에서 보고 편집할 수 있는 제안 메뉴를 추가했습니다. 판매 구단의 최소 수락 가능액, 제안 구단의 최대 제안 가능액, 선수 관심도를 함께 표시하며, 선수 계약 탭의 받은 제의에서도 제안 상세로 바로 이동할 수 있습니다.'),
                ('구단 전술 탭', '5칸 피치에서 선수를 끌어다 놓아 자유롭게 배치하고, 포메이션 자동 계산·팀 지시·세트피스(지침·전담 선수·자동 선택)·전술 템플릿 13종·주장단을 편집할 수 있습니다. 대표팀에도 전술 탭을 열었습니다.'),
                ('구단 역학 · 운영진 탭', '선수단 계층·사회 집단·분위기·사기·선수 간 연계·멘토링 짝을 조회·편집하는 역학 탭과, 구단별 운영진 감독 평가·운영진 요청(추가·수정·삭제)을 관리하는 운영진 탭을 추가했습니다.'),
                ('대회 규칙 · 상금 · 시즌 탭 및 다중수정', '대회 상세에 규칙(경기·형식 / 징계 / 이적·등록창 / 용병·선수단 / 비자·계약·재정), 상금, 시즌 탭을 추가했습니다. 대회 목록에서 VAR 사용 여부·교체 규정·승점·명성 등을 다중수정할 수 있습니다.'),
                ('국가 규칙 탭 및 대표팀 관리 확장', '국가 상세에 수도·권역·EU 여부 등을 추가하고, 국가 공통 규칙을 편집할 수 있는 규칙 탭을 신설했습니다(대회 규칙과 연동). 국가대표팀은 성인·U21·U19 간 이동과 스탭 11칸 배정을 지원합니다.'),
                ('실명화 기능 추가', '설정 › 실명화에서 가명 처리된 구단·대회·수상·경기장·일부 인물을 실제 이름으로 일괄 변경하고 원복할 수 있습니다. Shizuku 연동 시 changes.txt 적용·원복도 지원합니다.'),
                ('선수 · 스탭 · 구단 편집 확장', '선수·스탭 역할 추가·삭제·변환 및 직무 필터, 선수 상태 빠른 정리(최상의 몸상태·최상의 환경)·부상 남은 일수 편집·전 대회 경고 추가·불만 35종 추가/43종 해소·관계 유형 키워드, 구단 선수단·스탭 빠른 수정(+1년 계약 연장 등), 구단 6색·유니폼 6벌(2D 무늬·등판·등번호·아이콘 색상) 상세 편집, 코치 선호플레이, 구단 목록 필터 확장·다중수정을 추가했습니다.'),
                ('앱 내 업데이트 안내', '새 버전이 배포되면 시작 화면(저장하지 않은 변경이 없을 때)에서 바로 업데이트 안내를 띄웁니다.'),
            ]),
            ('사용성 · 화면 개선', [
                ('메뉴 정리 및 경기장 팝업', '기타 메뉴를 없애고, 구단 정보에서 홈 경기장 팝업을 바로 열어 도시 정보까지 편집할 수 있게 바꿨습니다.'),
                ('구단 교환 개편', '구단 교환을 대회 › 구단 탭으로 옮겨 해당 대회 구단 기준으로 간편하게 교환할 수 있습니다. 2군·B팀 교환을 허용하고, 새 시즌 전환 전 적용 안내와 자매 구단 자동 해지 조건 안내를 추가했습니다.'),
                ('로고 · 국기 · 얼굴 표시 확대', '목록과 경력·순위·상세 소속 옆에 구단 로고(대표팀은 국기)를 표시하고, 구단·국가·대회 선수단·전술·역학에도 작은 선수 얼굴을 표시합니다. 최근 연 파일 목록에서도 대표팀만 맡은 세이브는 국기로 구분됩니다.'),
                ('표 열 설정(⚙) 및 로딩 화면 개편', '선수·구단·제안·국가·대회 목록의 열 설정과 다중수정 화면을 통일했습니다. 로딩 화면은 실제 불러오기 단계와 게임 규칙 팁(79종)을 함께 보여 줍니다.'),
                ('확대 · 입력 및 영어 UI 다듬기', '키보드가 올라와도 핀치 확대가 유지되고, 확대 중에도 전술 드래그와 입력칸 커서 이동이 자연스럽게 동작합니다. 영어판 미번역 문구와 FMM27 공식 영문 용어·단복수 표기를 정리했습니다.'),
            ]),
            ('속도 개선', [
                ('세이브 불러오기 단축', '인물·능력치·구단·가치·전술·환생 큐 읽기 방식을 개선해 불러오기 시간을 크게 줄였습니다(22MB 세이브 PC 측정 기준 핵심 데이터 추출 18.1초 → 1.5초). 실제 체감은 세이브 크기와 기기에 따라 다를 수 있습니다.'),
                ('목록 필터 · 다중수정 최적화', '목록 필터 캐시를 구단·스탭·국가·대회 등으로 넓히고, 대량 수정 시 불필요한 화면 갱신을 줄였습니다.'),
            ]),
            ('인명 한글화', [
                ('이름·성 변경 방식 추가', '기존 "통칭을 한글로 생성·변경" 방식 외에 "이름과 성을 한글로 변경" 방식을 추가하고, 2단계 팝업에서 방식별 예시와 이력을 보며 적용·원복할 수 있게 개편했습니다.'),
                ('영어권 표기 규칙 개선', '위키데이터 기반으로 영어권 이름·성 변환 규칙을 보강하고 잘린 다단어 항목 등 오변환을 정리했습니다.'),
            ]),
            ('오류 수정', [
                ('구단 색상 바탕/글자 반전 수정', '구단 홈 색상의 배경색과 글자색이 반대로 표시·편집되던 문제를 고쳤습니다.'),
                ('구매 가능금액 과대 예측 수정', '사용자 구단의 구매 가능금액과 제안 상세 최소 수락 가능액이 실제보다 높게 계산되던 문제를 바로잡았습니다.'),
                ('미래 이적 표시 오류 수정', '합의된 미래 이적이 즉시 합류로 보이던 문제를 확정(미래) 및 합류 예정일 표시로 고쳤습니다.'),
                ('규칙 중복 및 화면 넘침 수정', '일부 리그에서 타 대회 임대 제한이 섞여 보이던 문제, 일부 규칙의 불필요한 숫자 표시, 긴 제목·금액 줄 넘침을 고쳤습니다.'),
                ('기타 버그 수정', '한글화 직후 이적 팝업에 이전 영어 이름이 남던 캐시 문제, 심판 화면의 잘못된 역할 추가 활성화, 모국어 딱지 겹침, 부상·불만 되돌리기 오류, 실명화 시 2군 이름 중복 충돌을 고쳤습니다.'),
            ]),
        ],
    }, {
        'v': '1.0.1',
        'date': '2026-11-21',
        'intro': '첫 릴리스(0.1.0) 이후 바뀐 내용입니다.',
        'groups': [
            ('새 기능', [
                ('환생 선수 원본 표시 개편', '세이브 슬롯 번호가 한 세계 안에서 바뀌지 않는다는 점을 이용해, 세계별로 슬롯의 처음 주인을 기록합니다. 환생 선수 상세 헤더에 원본 선수의 이름·생년·국적이 표시되고, 편집한 세이브에서도 이어집니다. 기기에서 게임 DB를 읽는 과정(Shizuku)은 더 이상 필요 없습니다. 같은 세계의 이전 세이브를 열어 두면 기록이 더 정확해집니다.'),
                ('핀치 확대', '두 손가락으로 1~3배 확대하고, 확대한 뒤에는 한 손가락으로 끌어 이동합니다. 가장자리에서는 목록 스크롤로 넘어갑니다.'),
                ('입력 편의', '주급·금액 입력칸에서 누른 위치에 커서가 들어갑니다. −/+ 단추를 꾹 누르면 반복되고, 작업 중 화면이 꺼지지 않으며, 목록으로 돌아오면 스크롤 위치를 기억합니다.'),
                ('대표팀 로고는 국기로', '성인·여자·U21 대표팀의 목록·상세·헤더 로고를 국가 국기로 표시합니다. 이 팀의 로고 등록·수정·삭제는 막았습니다.'),
                ('구단 선수단 탭에 얼굴', '선수 이름 옆에 선수 검색 결과와 같은 작은 얼굴이 나옵니다.'),
                ('영입명단 버튼 위치', '[현재 목록 전부 영입명단 추가] 단추를 "결과 N명" 바로 옆으로 옮겼습니다. 영어에서도 줄어들지 않고, 자리가 모자라면 아랫줄로 내려갑니다.'),
            ]),
            ('속도 개선', [
                ('스크롤·검색·상세', '스크롤 렌더링 병목을 줄이고, 선수 검색 결과를 캐시하고(폰 프로파일 빌드 기준 560ms → 23ms), 선수 상세의 재계산을 줄였습니다. 실제 기기의 릴리스 빌드 체감은 기기마다 다를 수 있습니다.'),
            ]),
            ('오류 수정', [
                ('열리지 않던 세이브', '26 때 시작한 일부 세이브가 invalid gameVersion2: unknown 으로 열리지 않던 문제를 고쳤습니다.'),
                ('영입명단(.lst) 불러오기', '게임이 한글·밑줄이 든 파일 이름을 거부했습니다. 내보내기 이름을 영문·숫자로 제한하고 기본 이름을 Shortlist1 로 바꿨습니다.'),
                ('그래픽 연동 분석 실패', '로고 묶음의 폴더 배치가 다른 경우와 목차 꼬리 형식이 다른 경우를 읽도록 고쳤습니다. 합성 파일로만 확인했으니 계속 실패하면 알려 주세요.'),
                ('입력칸 커서', '커서가 항상 끝에 고정되던 문제를 고쳤습니다.'),
            ]),
            ('통칭 한글화', [
                ('표기 사전 개선', '위키 검색 건수와 페이지뷰를 합산해 다시 판정한 322건과 권역 규칙 7건(Victor·Ayew·Tariq·Kasper·Fernandes·Mangas·Rafael)을 반영했습니다. 이미 한글화한 세이브는 설정 › 한글화에서 "전부 다시" 적용을 권장합니다.'),
            ]),
        ],
    }],
    'en': [{
        'v': '1.1.1',
        'date': '2026-12-05',
        'intro': 'What changed since 1.1.0. The first update after the official Google Play launch.',
        'groups': [
            ('New & Improved', [
                ('Two-step offer creation & pending offers', 'New offers are entered in two steps: offer info, then player contract negotiation (clubs-negotiating offers are added right away). Unsaved new offers are collected under [View pending offers], where you can edit them or cancel the addition in the same 3-column layout as existing offers (offer info, contract negotiation, negotiation outlook).'),
                ('Join timing filter', 'Added a [Join timing] filter to the offers list: immediate, end of season, next window opening, or a specific future date. You can also choose the join timing when entering a permanent transfer.'),
                ('Club & kit color picker', 'Pick the 6 club colors and kit colors in a color picker popup. You can type a color code or revert to the original color.'),
                ('Shortlist export & import fixes', 'Exporting a shortlist (.lst) now asks for a file name and then opens a folder picker starting at the game’s shortlists folder. Same-name files are overwritten only after confirmation, and the written file is checked after saving. External lists recount how many players were found or missing in the current save. Verified that a list exported from the app loads in the game.'),
                ('Shorter Korean club names', 'Cleaned up 5,329 official club names in the Korean real-name dictionary into natural short forms (e.g. FC Barcelona, Real Madrid CF). English names are unchanged.'),
            ]),
            ('Fixes', [
                ('Saves the game refused to load after editing competition rules', 'Fixed saves with edited competition rules failing to load in the game (“Unable to load saved data”). The competition data index is now updated together with the rules and checked before saving; a mismatch blocks the save. Verified loading an edited save on game 27.1.1.'),
                ('Multi-competition edit conflicts & speed', 'Fixed conflicts when editing progress data of several competitions at once and made bulk rule saving much faster.'),
                ('Saving uses less memory', 'When saving, MSE no longer keeps several copies of the ~80 MB save in memory and writes straight to a temporary file instead. Peak memory during saving is lower, reducing the chance of the app being stopped on low-memory devices.'),
                ('Real-names detection & revert button', 'Fixed English saves with a few Korean common names being detected as Koreanized, and the [Revert] button showing when there was nothing to revert. Added [Clean up changes.txt] for when only editor lines remain without save history.'),
                ('Tactics formation coordinates', 'Fixed formation coordinates not being written to the save after editing a tactic.'),
            ]),
        ],
    }, {
        'v': '1.1.0',
        'date': '2026-12-03',
        'intro': 'What changed since 1.0.1.',
        'groups': [
            ('New', [
                ('Offers menu & negotiation outlook', 'Added an Offers menu to view and edit active transfer/loan offers and agreed future transfers in one place. Shows the selling club’s minimum acceptable fee, the bidding club’s maximum offer, and player interest. You can also jump straight to offer details from Received Offers on a player’s contract tab.'),
                ('Club tactics tab', 'Freely drag and drop players across a 5-column pitch with automatic formation calculation, team instructions, set pieces (instructions, takers, auto-select), 13 tactical templates, and captains. Tactics tab is now also available for national teams.'),
                ('Club dynamics & board tabs', 'Added a Dynamics tab to view and edit squad hierarchy, social groups, atmosphere, morale, player partnerships, and mentoring pairs, plus a Board tab for board manager rating and board requests (add, edit, delete).'),
                ('Competition rules, prizes, season & bulk edit', 'Added Rules (Match & Format / Discipline / Transfer & Registration Windows / Foreign & Squad / Permits, Contracts & Finance), Prizes, and Season tabs to competitions. Bulk edit VAR, substitution rules, points, and reputation from the competition list.'),
                ('Nation rules & expanded national team management', 'Added capital, region, and EU status to nation info, plus a Nation Rules tab synced with competition rules. National teams now support switching between senior, U21, and U19 teams and assigning up to 11 staff slots.'),
                ('Real names', 'Added Settings › Real names to apply and revert real names for clubs, competitions, awards, stadiums, and select people. Also supports applying and reverting changes.txt via Shizuku.'),
                ('Expanded player, staff & club editing', 'Added role add/remove/convert and job filters for players and staff; quick status actions (Peak Condition / Peak Environment), injury days remaining, Add Booking across all competitions, 35 unhappiness additions / 43 resolutions, and relationship keywords; one-tap +1 year contract extension and status actions for club squads and staff; detailed editing of 6 club colors and 6 kits (2D pattern, back style, shirt number, icon colors); coach preferred moves; and expanded club filters and bulk editing.'),
                ('In-app update prompt', 'Prompts for updates on the start screen (when there are no unsaved changes) as soon as a new release is available.'),
            ]),
            ('UI & Usability', [
                ('Streamlined navigation & stadium popup', 'Removed the Misc menu and added a direct stadium popup from club info, including city editing.'),
                ('Reworked club swap', 'Moved Club Swap to Competition › Clubs so you can swap teams directly from a competition. B-teams and reserve teams are now allowed, with warnings for applying before the new season and for affiliate auto-cancellation conditions.'),
                ('More logos, flags & faces', 'Added club logos (and flags for national teams) next to club links across lists, career history, standings, and details, plus small player faces in club, nation, and competition squads, tactics, and dynamics. Recent saves managing only a national team now show the nation’s flag.'),
                ('Unified column settings & reworked loading screen', 'Unified column settings (⚙) and bulk-edit sheets across lists. The loading screen now shows actual loading stages alongside 79 game-rule tips.'),
                ('Zoom, input & English polish', 'Pinch zoom now stays active when the keyboard opens, and both tactics dragging and text cursor dragging work smoothly while zoomed. Filled in missing English strings and aligned attribute/position labels and singular/plural text with FMM27’s official English terminology.'),
            ]),
            ('Performance', [
                ('Much faster save loading', 'Reworked core data extraction (people, stats, clubs, values, tactics, regen queue) for substantially faster loading (18.1 s → 1.5 s for core export on a 22 MB save in PC benchmarks). Actual speed varies by save size and device.'),
                ('Filter caching & bulk-edit speed', 'Expanded list filter caching across clubs, staff, nations, and competitions, and reduced redundant redraws during large bulk edits.'),
            ]),
            ('Fixes', [
                ('Inverted club home colors', 'Fixed club home background and foreground colors being swapped in display and editing.'),
                ('Overestimated purchase price', 'Fixed user club purchase price and offer minimum acceptable fee being overestimated compared to actual negotiations.'),
                ('Future transfer display', 'Fixed agreed future transfers appearing as immediate moves; they now show as Agreed (Future) with the scheduled join date.'),
                ('Duplicate loan rules & layout overflows', 'Fixed other competitions’ loan rules mixing into leagues such as England, hid unused sentinel numbers in certain rules, and fixed long title and currency overflows.'),
                ('Other fixes', 'Fixed stale English names in the transfer picker right after name updates, disabled unsupported role additions on referees, fixed native language badge overlap, injury/unhappiness undo range errors, and reserve-team name conflicts during Real names.'),
            ]),
        ],
    }, {
        'v': '1.0.1',
        'date': '2026-11-21',
        'intro': 'What changed since the first release (0.1.0).',
        'groups': [
            ('New', [
                ('Regen original player, reworked', 'A save’s slot numbers stay fixed within one world, so the app now keeps a per-world record of each slot’s first owner. A regen’s detail header shows the original player’s name, birth year and nationality, and it carries over to edited saves. Reading the game database on the device (Shizuku) is no longer needed. Opening earlier saves of the same world makes the record more accurate.'),
                ('Pinch to zoom', 'Zoom 1x–3x with two fingers, then drag with one finger to move around. At the edge, dragging hands over to list scrolling.'),
                ('Input improvements', 'The cursor goes where you tap in wage and money fields. Hold −/+ to repeat, the screen stays awake while you work, and lists remember their scroll position.'),
                ('National team logos show the flag', 'Senior, women’s and U21 teams show their flag in lists, details and headers. Logo upload, edit and delete are disabled for these teams.'),
                ('Faces in the club squad tab', 'The same small face as in player search results now appears next to each name.'),
                ('Shortlist button placement', '“Add all in current list to shortlist” now sits right next to “N results”. It no longer shrinks in English and drops to the next line if space runs out.'),
            ]),
            ('Performance', [
                ('Scrolling, search and details', 'Removed a scroll-rendering bottleneck, cached player search results (560 ms → 23 ms in a phone profile build), and reduced recalculation on the player detail screen. Real-world feel on release builds varies by device.'),
            ]),
            ('Fixes', [
                ('Saves that would not open', 'Some saves started in FMM26 failed with invalid gameVersion2: unknown. They open now.'),
                ('Shortlist (.lst) import', 'The game rejects file names with certain characters. Export names are now limited to letters and digits, default Shortlist1.'),
                ('Graphics link analysis failed', 'Now reads logo packs with a different folder layout and packs whose index tail uses a different format. Verified with synthetic files only. Please report if it still fails.'),
                ('Input field cursor', 'Fixed the cursor being stuck at the end.'),
            ]),
        ],
    }],
}


def page(lang, section, content, extra_head=''):
    t = T[lang]
    other = 'en' if lang == 'ko' else 'ko'
    paths = ['index.html', 'guide.html', 'updates.html', 'notices.html', '../privacy/' + lang + '.html']
    nav = ''.join(
        f'<a {"aria-current=page" if i == section else ""} href="{p}">{escape(x)}</a>'
        for i, (x, p) in enumerate(zip(t['nav'], paths))
    )
    return (
        f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<meta name="theme-color" content="#0d1824">'
        f'<title>{escape(t["nav"][section])} | Manager Save Editor</title>'
        f'<link rel="icon" href="../assets/icon.png">'
        f'<link rel="stylesheet" href="../site.css">'
        f'<link rel="stylesheet" href="../pages.css">'
        f'<link rel="stylesheet" href="../night.css?v=9">'
        f'{extra_head}'
        f'<script src="../pages.js?v=night4" defer></script></head><body>'
        f'<header class="header"><a class="brand" href="index.html">'
        f'<img src="../assets/icon.png" alt=""><span>MSE <small>MANAGER SAVE EDITOR</small></span></a>'
        f'<nav id="nav" aria-label="Navigation">{nav}</nav>'
        f'<div class="controls">'
        f'<a class="language" href="../{other}/{["index.html", "guide.html", "updates.html", "notices.html"][section]}" '
        f'aria-label="{"Switch to English" if lang == "ko" else "한국어로 변경"}">{"EN" if lang == "ko" else "한국어"}</a>'
        f'<button class="menu" id="menu" type="button" aria-expanded="false" aria-controls="nav" '
        f'aria-label="{"메뉴" if lang == "ko" else "Menu"}"><span></span><span></span></button>'
        f'</div></header>{content}'
        f'<footer><a class="brand" href="index.html"><img src="../assets/icon.png" alt="">'
        f'<span>MSE <small>MANAGER SAVE EDITOR</small></span></a>'
        f'<p>{t["footer"]}</p><div>'
        f'<a href="../privacy/{lang}.html">{t["nav"][4]}</a>'
        f'<a href="mailto:young.k.labs@gmail.com">{t["contact"]}: young.k.labs@gmail.com</a>'
        f'</div><small>© MANAGER SAVE EDITOR</small></footer></body></html>'
    )


GROUPS = [
    ('scouting', '스카우팅', 'Scouting', [1, 2, 3, 4, 5]),
    ('player', '선수 편집', 'Player editing', [6, 7, 8, 9, 10, 11, 12, 13]),
    ('club', '구단 · 전술', 'Clubs & tactics', [14, 15, 16, 17, 18, 19, 20]),
    ('staff', '스탭 · 대표팀', 'Staff & national teams', [21, 22, 23]),
    ('world', '국가 · 대회 · 규칙', 'Nations & rules', [24, 25, 26]),
    ('addons', '그래픽 · 부가기능', 'Graphics & add-ons', [27, 28, 29]),
]

WHY_CARDS = {
    'ko': [
        ('01', '엔진 기반 스카우팅', 'docs/images/05_offers/01_offer_detail.png', ['환생 원본 선수 추적', '최소 수락액 · 협상 전망', '포지션 · 성장 레이팅 비교']),
        ('02', '선수 · 전술 · 구단 제어', 'docs/images/04_clubs/03_club_tactics.png', ['능력치 · 히든 · 엔진 성장', '5칸 전술 자유 드래그 배치', '재정 · 제휴 · 다중 수정']),
        ('03', '세계 · 리그 규칙 편집', 'docs/images/07_competitions/04_comp_rules_squad.png', ['구단 리그 스왑 (2군 포함)', '외국인 · 임대 · 비자 · 상금', '내 감독 직책 자유 전환']),
        ('04', '실명화 · 한글화 · 그래픽', 'docs/images/09_extras/01_realname_modal.png', ['구단 · 대회 · 경기장 실명화', '인명 한글화 (2가지 방식)', '얼굴 · 로고 · 유니폼 FMF 편집']),
    ],
    'en': [
        ('01', 'Engine-level scouting', 'docs/images/05_offers/01_offer_detail.png', ['Trace regen original players', 'Min acceptable fee & offer outlook', 'Current vs. growth role ratings']),
        ('02', 'Player, tactics & club control', 'docs/images/04_clubs/03_club_tactics.png', ['Attributes, hidden stats & growth', '5-column free-drag pitch tactics', 'Finances, affiliates & bulk edit']),
        ('03', 'World & league rules', 'docs/images/07_competitions/04_comp_rules_squad.png', ['Swap clubs across leagues (incl. B-teams)', 'Foreign, loan, permit & prize rules', 'Free manager job & NT switching']),
        ('04', 'Real names, Koreanize & graphics', 'docs/images/09_extras/01_realname_modal.png', ['One-click real club/comp/stadium names', 'Korean name localization (2 modes)', 'Edit faces, logos & kits in .fmf packs']),
    ],
}

HOW_STEPS = {
    'ko': [
        ('01', '내보내기', 'FMM27 게임 메뉴에서 Export Save로 .fms 파일을 추출합니다.'),
        ('02', '열기 · 편집', 'MSE에서 파일을 열어 선수·전술·구단·규칙·실명화를 편집합니다.'),
        ('03', '변경 검토 · 저장', '저장 전 변경 전/후 값을 대조하고 불필요한 항목은 취소한 뒤 저장합니다.'),
        ('04', '가져오기', 'FMM27의 Import Save로 수정본을 불러와 새로 생긴 슬롯으로 플레이합니다.'),
    ],
    'en': [
        ('01', 'Export Save', 'Use Export Save in FMM27 to extract your .fms file to device storage.'),
        ('02', 'Open & Edit', 'Open the .fms file in MSE to edit players, tactics, clubs, rules, or real names.'),
        ('03', 'Review & Save', 'Inspect every before/after change, undo any item if needed, and save safely.'),
        ('04', 'Import Save', 'Run Import Save in FMM27 and load the newly created save slot to play.'),
    ],
}

FAQS = {
    'ko': [
        ('루팅이 필요한가요?', '아니요. 루팅 없이 Android 기본 파일 선택기(SAF)로 세이브를 열고 저장합니다.'),
        ('Shizuku 없이도 쓸 수 있나요?', '네. 선수·스탭·구단·전술·제안·국가·대회 등 모든 .fms 세이브 편집은 Shizuku 없이 100% 동작합니다. Shizuku는 게임 폴더의 .fmf 그래픽(얼굴·로고·유니폼) 편집과 대회 실명화(changes.txt)를 쓸 때만 선택적으로 연동합니다.'),
        ('iOS도 지원하나요?', '현재는 Android 전용으로 제공됩니다.'),
        ('세이브 파일이 망가지면 어쩌죠?', 'MSE는 전체 파일을 덮어쓰지 않고 검증된 바이트 위치만 정밀 패치하며 저장 전 변경 검토를 제공합니다. 다만 저장 시 원본 파일에 기록되므로 큰 편집 전에는 원본 .fms 파일을 별도 폴더에 백업해 두는 것을 권장합니다.'),
    ],
    'en': [
        ('Does it require root?', 'No. MSE works without root using Android’s standard Storage Access Framework (SAF) file picker.'),
        ('Can I use MSE without Shizuku?', 'Yes. All .fms save editing (players, staff, clubs, tactics, offers, nations, competitions) works 100% without Shizuku. Shizuku is optional and only needed for .fmf graphics editing and competition real names (changes.txt).'),
        ('Is iOS supported?', 'MSE is currently available for Android only.'),
        ('Is my save file safe?', 'MSE patches only verified byte ranges instead of rewriting the whole file blindly, and shows a full before/after review before saving. Because saving overwrites the opened file, we always recommend keeping a backup copy of your original .fms file.'),
    ],
}

def render_marks(marks):
    if not marks:
        return ''
    paths = []
    for cx, cy, rx, ry in marks:
        for pass_no in range(2):
            points = []
            for j in range(73):
                angle = j / 72 * math.tau
                wobble = 1 + 0.018 * math.sin(angle * 5 + pass_no) + 0.012 * math.cos(angle * 3)
                x = cx + rx * wobble * math.cos(angle) + pass_no * 3
                y = cy + ry * wobble * math.sin(angle) + pass_no * 2
                points.append(f'{x:.1f},{y:.1f}')
            paths.append(
                f'<path d="M {" L ".join(points)}" fill="none" stroke="#ff4545" '
                f'stroke-width="{5 if pass_no == 0 else 2.5}" opacity="{0.95 if pass_no == 0 else 0.65}" '
                f'stroke-linecap="round" stroke-linejoin="round"/>'
            )
    return '<svg class="pencil-mark" viewBox="0 0 2280 1080" aria-hidden="true">' + ''.join(paths) + '</svg>'


stories_all = json.loads((root / 'features.json').read_text(encoding='utf-8'))

for lang, t in T.items():
    d = root / lang
    d.mkdir(exist_ok=True)
    stories = stories_all[lang]
    is_ko = (lang == 'ko')

    # Map feature index (1-based) to group key
    idx_to_group = {}
    for gkey, _, _, nums in GROUPS:
        for n in nums:
            idx_to_group[n] = gkey

    def screens_html(screens):
        figs = []
        for img_path, caption, marks in screens:
            figs.append(
                f'<figure class="real-screen">'
                f'<a href="../{escape(img_path)}" class="screenshot-link">'
                f'<img src="../{escape(img_path)}" alt="{escape(caption)}" loading="lazy" width="2280" height="1080">'
                f'{render_marks(marks)}'
                f'</a>'
                f'<figcaption>{escape(caption)}<span>{"눌러서 크게 보기" if is_ko else "Tap to enlarge"}</span></figcaption>'
                f'</figure>'
            )
        return f'<div class="screen-stack">{"".join(figs)}</div>'

    features_html = ''.join(
        f'<article class="discovery feature-story" id="feature-{i + 1}" data-group="{idx_to_group[i + 1]}">'
        f'<div class="discovery-copy">'
        f'<p class="discovery-kicker">{escape(item["name"])}</p>'
        f'<h3>{escape(item["headline"])}</h3>'
        f'<p>{escape(item["desc"])}</p>'
        f'<a href="guide.html#{escape(item["anchor"])}">{"관련 상세 사용법 →" if is_ko else "Read detailed guide →"}</a>'
        f'</div>'
        f'{screens_html(item["screens"])}'
        f'</article>'
        for i, item in enumerate(stories)
    )

    feature_nav = ''.join(
        f'<div class="feature-group"><h3>{ko_t if is_ko else en_t}</h3>'
        + ''.join(
            f'<a href="#feature-{n}" data-group="{gkey}">{escape(stories[n - 1]["name"])}</a>'
            for n in nums if n <= len(stories)
        )
        + '</div>'
        for gkey, ko_t, en_t, nums in GROUPS
    )

    mob_tabs = ''.join(
        f'<button type="button" class="scout-mob-chip" data-group="{gkey}" aria-pressed="{"true" if gi == 0 else "false"}">'
        f'{ko_t if is_ko else en_t}</button>'
        for gi, (gkey, ko_t, en_t, _) in enumerate(GROUPS)
    )

    why_html = ''.join(
        f'<article class="why-card">'
        f'<a class="why-thumb screenshot-link" href="../{escape(img_path)}">'
        f'<img src="../{escape(img_path)}" alt="{escape(title)}" loading="lazy" width="2280" height="1080">'
        f'</a>'
        f'<div class="why-body"><span class="why-num">{num}</span><h3>{escape(title)}</h3>'
        f'<ul>{"".join(f"<li>{escape(pt)}</li>" for pt in pts)}</ul></div></article>'
        for num, title, img_path, pts in WHY_CARDS[lang]
    )

    how_html = ''.join(
        f'<article class="how-step"><span class="how-num">{num}</span><h3>{escape(title)}</h3><p>{escape(desc)}</p></article>'
        for num, title, desc in HOW_STEPS[lang]
    )

    faq_html = ''.join(
        f'<details class="faq-item"><summary>{escape(q)}</summary><p>{escape(a)}</p></details>'
        for q, a in FAQS[lang]
    )

    hero_title = 'FMM27 세이브,<br><em>폰에서 내 마음대로.</em>' if is_ko else 'Your FMM27 save,<br><em>fully in your hands.</em>'
    hero_lead = (
        '루팅 없이 Android에서 선수·전술·구단·리그 규칙·실명화·한글화까지 직접 편집하는 FMM27 전용 세이브 에디터.'
        if is_ko else
        'Edit players, tactics, clubs, league rules, real names, and graphics directly on Android—no root required.'
    )
    hero_badges = (
        ['FMM27 전용', 'Android · 루팅 불필요', '저장 전 변경 검토']
        if is_ko else
        ['For FMM27', 'Android · No Root', 'Review Before Saving']
    )
    badges_html = ''.join(f'<span>{escape(b)}</span>' for b in hero_badges)

    play_svg = '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3.6 2.3c-.4.4-.6 1-.6 1.7v16c0 .7.2 1.3.6 1.7l.1.1 9-9v-.2l-9-9-.1.1zm12 12.1-3-3v-.2l3-3 .1.1 3.5 2c1 .6 1 1.5 0 2.1l-3.5 2-.1-.1zm-1.1 1.1-1.9-1.9-8.1 8.1c.4.4 1.1.5 1.9.1l8.1-4.6v-1.7zm0-7V6.8L6.4 2.2c-.8-.4-1.5-.3-1.9.1l8.1 8.1 1.9-1.9z"/></svg>'
    hero_dl_label = t['download']

    home = f'''<main>
 <section class="hero night-hero">
  <div class="hero-inner">
   <div class="hero-copy">
    <p class="kicker">FOOTBALL MANAGER MOBILE 2027</p>
    <h1>{hero_title}</h1>
    <p class="lead">{hero_lead}</p>
    <div class="actions hero-actions">
     <a class="button primary play-btn" href="{PLAY_URL}" target="_blank" rel="noopener">{play_svg}<span>{hero_dl_label}</span></a>
     <a class="button ghost" href="#features">{"주요 기능 살펴보기" if is_ko else "Explore features"}</a>
     <a class="button ghost" href="guide.html">{t["guide"]}</a>
    </div>
    <div class="hero-badges">{badges_html}</div>
   </div>
   <figure class="hero-shot">
    <a class="screenshot-link" href="../assets/screens/05_rating.png">
     <img src="../assets/screens/05_rating.png" width="2280" height="1080" fetchpriority="high" alt="{"선수 프로필과 포지션별 레이팅" if is_ko else "Player profile and position ratings"}">
    </a>
    <figcaption>{"선수 프로필과 포지션별 레이팅 · 눌러서 크게 보기" if is_ko else "Player profile and position ratings · Tap to enlarge"}</figcaption>
   </figure>
  </div>
 </section>

 <section class="section why-section">
  <div class="section-heading">
   <h2>{"한눈에 보는 MSE" if is_ko else "Why MSE?"}</h2>
   <p>{"단순한 능력치 수정을 넘어, 스카우팅·전술·리그 규칙·실명화까지 한 앱에서 해결합니다." if is_ko else "More than a stat editor—scouting, tactics, league rules, real names, and graphics in one app."}</p>
  </div>
  <div class="why-grid">{why_html}</div>
 </section>

 <section class="section scout-section" id="features">
  <div class="section-heading">
   <h2>{"주요 기능" if is_ko else "Key Features"}</h2>
   <p>{"항목을 선택하면 실제 화면과 상세 사용법을 바로 확인할 수 있습니다." if is_ko else "Pick any feature to preview the real screen and jump straight to its detailed guide."}</p>
  </div>
  <div class="scout-mob-tabs" role="tablist" aria-label="{"기능 분류" if is_ko else "Feature categories"}">{mob_tabs}</div>
  <div class="scout-console">
   <nav class="scout-nav" aria-label="{"기능 선택" if is_ko else "Choose a feature"}">{feature_nav}</nav>
   <div class="discovery-list scout-reports">{features_html}</div>
  </div>
 </section>

 <section class="section how-section">
  <div class="section-heading">
   <h2>{"어떻게 사용하나요?" if is_ko else "How It Works"}</h2>
   <p>{"네 단계로 간단하게 세이브를 편집하고 게임에 반영할 수 있습니다." if is_ko else "Four straightforward steps from your game to MSE and back."}</p>
  </div>
  <div class="how-steps">{how_html}</div>
  <div class="how-safety">
   <strong>{"안전 원칙" if is_ko else "Safety First"}</strong>
   <p>{"루팅이 필요 없으며, 저장 전 변경 검토 창에서 모든 수정 전/후 값을 확인하고 개별 취소할 수 있습니다. 저장 시 원본 파일에 기록되므로 작업 전 원본 백업을 권장합니다." if is_ko else "No root needed. Review every before/after change and undo individual items before saving. Always keep a backup copy of your original .fms file."}</p>
  </div>
 </section>

 <section class="section faq-section">
  <div class="section-heading">
   <h2>{"자주 묻는 질문" if is_ko else "Quick FAQ"}</h2>
  </div>
  <div class="faq-list">{faq_html}</div>
 </section>

 <section class="download-section" id="download">
  <div class="section download-inner">
   <div>
    <h2>{"Google Play에서 다운로드" if is_ko else "Get it on Google Play"}</h2>
    <p>{"Android에서 바로 설치하거나, PC에서는 QR 코드를 스마트폰으로 스캔해 Google Play로 이동할 수 있습니다." if is_ko else "Install directly on Android, or scan the QR code with your phone to open Google Play."}</p>
    <div class="download-actions">
     <a class="button primary play-btn" href="{PLAY_URL}" target="_blank" rel="noopener">{play_svg}<span>{t["download"]}</span></a>
     <a class="button ghost" href="guide.html">{"상세 사용법 보기" if is_ko else "Read the guide"}</a>
     <a class="button ghost" href="updates.html">{"업데이트 정보 보기" if is_ko else "View updates"}</a>
    </div>
   </div>
   <a class="qr-card" href="{PLAY_URL}" target="_blank" rel="noopener" aria-label="{t["download"]}">
    <img src="../assets/play-qr.png" width="160" height="160" loading="lazy" alt="{"Google Play 다운로드 QR 코드" if is_ko else "Google Play download QR code"}">
    <span>{t["qr"]}</span>
   </a>
  </div>
 </section>
</main>'''

    (d / 'index.html').write_text(page(lang, 0, home), encoding='utf-8')

    guide_head = '<link rel="stylesheet" href="../guide.css?v=1"><script src="../guide.js?v=1" defer></script>'
    toc_label = '목차' if is_ko else 'Contents'
    close_label = '닫기' if is_ko else 'Close'
    prev_label = '이전 문서' if is_ko else 'Previous'
    next_label = '다음 문서' if is_ko else 'Next'
    guide = (
        f'<main class="guide-shell" id="guide-app">'
        f'<div class="guide-mobile-bar">'
        f'<button class="guide-toc-btn" id="guide-toc-btn" type="button" aria-expanded="false" aria-controls="guide-sidebar">☰ {toc_label}</button>'
        f'<span class="guide-mobile-current" id="guide-mobile-current">{escape(t["wiki_title"])}</span>'
        f'<div class="guide-mobile-nav-btns">'
        f'<button id="guide-mobile-prev" type="button" aria-label="{prev_label}">‹</button>'
        f'<button id="guide-mobile-next" type="button" aria-label="{next_label}">›</button>'
        f'</div></div>'
        f'<div class="guide-backdrop" id="guide-backdrop"></div>'
        f'<div class="guide-grid">'
        f'<aside class="guide-sidebar" id="guide-sidebar" aria-label="{toc_label}">'
        f'<div class="guide-sidebar-head">'
        f'<div class="guide-sidebar-title-row"><span class="guide-sidebar-title">{escape(t["wiki_title"])} · {toc_label}</span>'
        f'<button class="guide-drawer-close" id="guide-drawer-close" type="button" aria-label="{close_label}">×</button></div>'
        f'<input class="guide-search" id="guide-search" type="search" autocomplete="off">'
        f'</div>'
        f'<nav class="guide-tree" id="guide-tree" aria-label="{toc_label}"></nav>'
        f'</aside>'
        f'<div class="guide-main">'
        f'<div class="guide-breadcrumb" id="guide-breadcrumb"></div>'
        f'<article class="guide-article" id="guide-article"><div class="guide-loading">{"문서를 불러오는 중…" if is_ko else "Loading guide…"}</div></article>'
        f'<nav class="guide-pager" id="guide-pager" aria-label="Pagination"></nav>'
        f'</div></div></main>'
    )
    (d / 'guide.html').write_text(page(lang, 1, guide, extra_head=guide_head), encoding='utf-8')

    MAX_RELEASE_CHIPS = 5
    latest_badge = '최신' if is_ko else 'Latest'
    chips_label = '버전 바로가기' if is_ko else 'Jump to version'
    older_label = '이전 버전 선택' if is_ko else 'Older versions'

    def rel_id(v):
        return 'v' + v

    def chip_html(i, r):
        rid = rel_id(r['v'])
        badge = f'<span class="release-badge">{latest_badge}</span>' if i == 0 else ''
        cur = ' aria-current="true"' if i == 0 else ''
        return (
            f'<a class="release-chip" href="#{escape(rid)}" data-release="{escape(rid)}"{cur}>'
            f'<strong>{escape(r["v"])}</strong><time>{escape(r["date"])}</time>{badge}</a>'
        )

    def rel_html(i, r):
        rid = rel_id(r['v'])
        is_open = ' open' if i == 0 else ''
        badge = f'<span class="release-badge">{latest_badge}</span>' if i == 0 else ''
        g = ''.join(
            '<h3>' + escape(h) + '</h3><ul>'
            + ''.join('<li>' + ('<strong>' + escape(a) + '</strong> ' if a else '') + escape(b) + '</li>' for a, b in items)
            + '</ul>'
            for h, items in r['groups']
        )
        return (
            f'<details class="release" id="{escape(rid)}"{is_open}>'
            f'<summary class="release-head"><div class="release-head-main">'
            f'<h2>{escape(r["v"])}</h2><time>{escape(r["date"])}</time>{badge}'
            f'</div><span class="release-chevron" aria-hidden="true"></span></summary>'
            f'<div class="release-body"><p>{escape(r["intro"])}</p>{g}</div>'
            f'</details>'
        )

    rels = REL[lang]
    recent_rels = rels[:MAX_RELEASE_CHIPS]
    older_rels = rels[MAX_RELEASE_CHIPS:]
    older_select = ''
    if older_rels:
        opts = ''.join(
            f'<option value="{escape(rel_id(r["v"]))}">{escape(r["v"])} ({escape(r["date"])})</option>'
            for r in older_rels
        )
        older_select = (
            f'<select class="release-select" aria-label="{escape(older_label)}">'
            f'<option value="">{escape(older_label)} ({len(older_rels)})</option>'
            f'{opts}</select>'
        )

    chips_nav = (
        f'<nav class="release-chips" aria-label="{escape(chips_label)}">'
        + ''.join(chip_html(i, r) for i, r in enumerate(recent_rels))
        + older_select
        + '</nav>'
    )
    updates = (
        f'<main class="updates-wrap"><h1>{t["updates"]}</h1>'
        f'<p class="updates-lead">{t["updates_sub"]}</p>'
        f'{chips_nav}'
        f'{"".join(rel_html(i, r) for i, r in enumerate(rels))}'
        f'</main>'
    )
    (d / 'updates.html').write_text(page(lang, 2, updates), encoding='utf-8')

    # 공지사항(게시판): 같은 notices.json 을 notices.js 가 읽어 그린다(앱 시작 팝업과 같은 파일).
    notices = (
        f'<main class="updates-wrap notices-wrap"><h1>{t["nav"][3]}</h1>'
        f'<p class="updates-lead">{t["notices_sub"]}</p>'
        f'<div id="notices" class="notice-board" data-json="../notices.json" '
        f'data-empty="{escape(t["notices_empty"])}" data-error="{escape(t["notices_error"])}" '
        f'data-page-label="{escape(t["notices_page"])}">'
        f'<div class="notice-head"><span>{t["notices_no"]}</span><span>{t["notices_title"]}</span><span>{t["notices_date"]}</span></div>'
        f'<p class="notice-state">{t["notices_loading"]}</p></div>'
        f'<noscript><p class="notice-state">{t["notices_error"]}</p></noscript>'
        f'</main>'
    )
    notices_head = '<link rel="stylesheet" href="../notices.css?v=1"><script src="../notices.js?v=1" defer></script>'
    (d / 'notices.html').write_text(page(lang, 3, notices, extra_head=notices_head), encoding='utf-8')

print('build_pages.py DONE (ko & en: index, guide, updates, notices)')
