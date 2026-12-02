from pathlib import Path
from html import escape
import json
import math

root = Path(__file__).resolve().parent

T = {
    'ko': {
        'nav': ['MSE 소개', '주요 사용법', '업데이트 정보', '개인정보처리방침'],
        'guide': '사용법 보기',
        'download': 'Google Play 출시 준비 중',
        'qr': '다운로드 QR 준비 중',
        'wiki_title': '주요 사용법',
        'updates': '업데이트 정보',
        'updates_sub': '새 버전이 배포될 때마다 변경사항을 이곳에 기록합니다.',
        'footer': '비공식 앱입니다. 게임 제작사 및 배급사와 관계가 없습니다.',
        'contact': '문의',
    },
    'en': {
        'nav': ['About MSE', 'User guide', 'Updates', 'Privacy policy'],
        'guide': 'View the guide',
        'download': 'Coming soon to Google Play',
        'qr': 'Download QR coming soon',
        'wiki_title': 'User guide',
        'updates': 'Updates',
        'updates_sub': 'Changes for each new release will be recorded here.',
        'footer': 'An unofficial app, not affiliated with the game’s developer or publisher.',
        'contact': 'Contact',
    },
}

REL = {
    'ko': [{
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
    paths = ['index.html', 'guide.html', 'updates.html', '../privacy/' + lang + '.html']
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
        f'<link rel="stylesheet" href="../night.css?v=6">'
        f'{extra_head}'
        f'<script src="../pages.js?v=night2" defer></script></head><body>'
        f'<header class="header"><a class="brand" href="index.html">'
        f'<img src="../assets/icon.png" alt=""><span>MSE <small>MANAGER SAVE EDITOR</small></span></a>'
        f'<nav id="nav" aria-label="Navigation">{nav}</nav>'
        f'<div class="controls">'
        f'<a class="language" href="../{other}/{["index.html", "guide.html", "updates.html"][section]}" '
        f'aria-label="{"Switch to English" if lang == "ko" else "한국어로 변경"}">{"EN" if lang == "ko" else "한국어"}</a>'
        f'<button class="menu" id="menu" type="button" aria-expanded="false" aria-controls="nav" '
        f'aria-label="{"메뉴" if lang == "ko" else "Menu"}"><span></span><span></span></button>'
        f'</div></header>{content}'
        f'<footer><a class="brand" href="index.html"><img src="../assets/icon.png" alt="">'
        f'<span>MSE <small>MANAGER SAVE EDITOR</small></span></a>'
        f'<p>{t["footer"]}</p><div>'
        f'<a href="../privacy/{lang}.html">{t["nav"][3]}</a>'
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
    hero_dl_label = 'Google Play 다운로드 (출시 준비 중)' if is_ko else 'Google Play (Coming soon)'

    home = f'''<main>
 <section class="hero night-hero">
  <div class="hero-inner">
   <div class="hero-copy">
    <p class="kicker">FOOTBALL MANAGER MOBILE 2027</p>
    <h1>{hero_title}</h1>
    <p class="lead">{hero_lead}</p>
    <div class="actions hero-actions">
     <a class="button primary play-btn" href="#download">{play_svg}<span>{hero_dl_label}</span></a>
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
    <h2>{"Google Play에서 만나보세요" if is_ko else "Coming to Google Play"}</h2>
    <p>{"출시 후 다운로드 링크와 QR 코드를 이곳에서 확인할 수 있습니다." if is_ko else "The download link and QR code will appear here once the app is available."}</p>
    <div class="download-actions">
     <span class="button primary play-btn disabled" aria-disabled="true">{play_svg}<span>{t["download"]}</span></span>
     <a class="button ghost" href="guide.html">{"상세 사용법 보기" if is_ko else "Read the guide"}</a>
     <a class="button ghost" href="updates.html">{"업데이트 정보 보기" if is_ko else "View updates"}</a>
    </div>
   </div>
   <div class="qr-placeholder">{t["qr"]}</div>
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

    def rel_html(r):
        g = ''.join(
            '<h3>' + escape(h) + '</h3><ul>'
            + ''.join('<li>' + ('<strong>' + escape(a) + '</strong> ' if a else '') + escape(b) + '</li>' for a, b in items)
            + '</ul>'
            for h, items in r['groups']
        )
        return f'<article class="release"><header><h2>{r["v"]}</h2><time>{r["date"]}</time></header><p>{escape(r["intro"])}</p>{g}</article>'

    updates = f'<main class="updates-wrap"><h1>{t["updates"]}</h1><p class="updates-lead">{t["updates_sub"]}</p>{"".join(rel_html(r) for r in REL[lang])}</main>'
    (d / 'updates.html').write_text(page(lang, 2, updates), encoding='utf-8')

print('build_pages.py DONE (ko & en: index, guide, updates)')
