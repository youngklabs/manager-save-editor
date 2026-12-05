// 공지사항 게시판: notices.json(앱 시작 팝업과 같은 파일)을 읽어 최신순으로 보여 준다. 제목을 누르면 아래로 펼친다.
(function () {
  var box = document.getElementById('notices');
  if (!box) return;
  var lang = document.documentElement.lang || 'ko';
  var PAGE = 10;

  // 앱과 같은 규칙: 정확한 코드 → 기본 코드 → defaultLang(없으면 en) → 첫 항목
  function norm(s) { return String(s).toLowerCase().replace(/_/g, '-'); }
  function pick(map, def) {
    if (!map || typeof map !== 'object') return '';
    var by = {}, keys = Object.keys(map), i;
    for (i = 0; i < keys.length; i++) if (typeof map[keys[i]] === 'string') by[norm(keys[i])] = map[keys[i]];
    var l = norm(lang), order = [l, l.split('-')[0]];
    if (def) order.push(norm(def));
    order.push('en');
    for (i = 0; i < order.length; i++) if (by[order[i]] !== undefined) return by[order[i]];
    var first = Object.keys(by)[0];
    return first === undefined ? '' : by[first];
  }

  function day(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s);
    if (!m) return null;
    var d = new Date(+m[1], +m[2] - 1, +m[3]);
    return d.getFullYear() === +m[1] && d.getMonth() === +m[2] - 1 && d.getDate() === +m[3] ? d : null;
  }

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined) e.textContent = text;
    return e;
  }

  function state(msg) {
    var old = box.querySelector('.notice-state');
    if (old) old.remove();
    box.appendChild(el('p', 'notice-state', msg));
  }

  function render(items, page) {
    Array.prototype.slice.call(box.children).forEach(function (c) { if (!c.classList.contains('notice-head')) c.remove(); });
    var pages = Math.max(1, Math.ceil(items.length / PAGE));
    page = Math.min(Math.max(1, page), pages);
    items.slice((page - 1) * PAGE, page * PAGE).forEach(function (n) {
      var d = el('details', 'notice-item');
      var s = el('summary');
      s.appendChild(el('span', 'no', String(n.id)));
      s.appendChild(el('span', 'tt', n.title));
      s.appendChild(el('time', '', n.date));
      d.appendChild(s);
      d.appendChild(el('div', 'notice-body', n.body)); // textContent: 본문의 HTML 은 해석하지 않는다
      box.appendChild(d);
    });
    if (pages > 1) {
      var pager = el('nav', 'notice-pager');
      pager.setAttribute('aria-label', box.dataset.pageLabel || 'Pages');
      for (var p = 1; p <= pages; p++) {
        (function (p) {
          var b = el('button', '', String(p));
          b.type = 'button';
          if (p === page) b.setAttribute('aria-current', 'page');
          b.addEventListener('click', function () { render(items, p); box.scrollIntoView({ block: 'start' }); });
          pager.appendChild(b);
        })(p);
      }
      box.appendChild(pager);
    }
  }

  fetch(box.dataset.json + '?t=' + Date.now(), { cache: 'no-store' })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (list) {
      if (!Array.isArray(list)) throw new Error('format');
      var today = new Date(); today.setHours(0, 0, 0, 0);
      var seen = {}, items = [];
      list.forEach(function (n) {
        if (!n || typeof n.id !== 'number' || seen[n.id]) return;
        var d = day(n.date);
        if (!d || d > today) return; // 앱과 같이 미래 날짜는 아직 보이지 않는다
        var title = pick(n.title, n.defaultLang), body = pick(n.body, n.defaultLang);
        if (!title) return;
        seen[n.id] = 1;
        items.push({ id: n.id, date: n.date, title: title, body: body });
      });
      items.sort(function (a, b) { return a.date < b.date ? 1 : a.date > b.date ? -1 : b.id - a.id; });
      if (!items.length) return state(box.dataset.empty);
      render(items, 1);
    })
    .catch(function () { state(box.dataset.error); });
})();
