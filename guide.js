(() => {
  const root = document.querySelector('#guide-app');
  if (!root) return;

  const lang = document.documentElement.lang === 'en' ? 'en' : 'ko';
  const isKo = lang === 'ko';
  const docsBase = `../docs/${lang}/`;
  const summaryUrl = `${docsBase}SUMMARY.md`;

  const I18N = {
    toc: isKo ? '목차' : 'Contents',
    searchPlaceholder: isKo ? '기능 검색 (예: CA, 이적, 실명화)…' : 'Filter topics (e.g. CA, transfer, real names)…',
    noMatch: isKo ? '일치하는 항목이 없습니다.' : 'No matching topics.',
    prev: isKo ? '← 이전 문서' : '← Previous',
    next: isKo ? '다음 문서 →' : 'Next →',
    loading: isKo ? '문서를 불러오는 중…' : 'Loading guide…',
    loadError: isKo ? '문서를 불러오지 못했습니다. 잠시 후 다시 시도해 주세요.' : 'Failed to load this guide page.',
    zoomHint: isKo ? '눌러서 크게 보기' : 'Tap to enlarge',
    close: isKo ? '닫기' : 'Close',
  };

  // Map legacy anchors from index.html ("Related guide") to new feature MD paths
  const LEGACY_MAP = {
    'getting-started': '00_getting_started/01_export_fmm27.md',
    'save': '00_getting_started/04_save_and_backup.md',
    'search': '02_players/02_filter_and_or.md',
    'player': '02_players/06_ability_ca_pa.md',
    'regens': '02_players/15_relations_rating_regen.md',
    'transfers': '02_players/11_transfer_loan_future.md',
    'clubs': '07_competitions/02_club_swap.md',
    'world': '06_nations/01_nation_search_and_info.md',
    'graphics': '08_settings/02_fmf_graphics_edit.md',
    'settings': '08_settings/01_display_and_units.md',
  };

  const sidebar = document.querySelector('#guide-sidebar');
  const backdrop = document.querySelector('#guide-backdrop');
  const tocBtn = document.querySelector('#guide-toc-btn');
  const drawerClose = document.querySelector('#guide-drawer-close');
  const searchInput = document.querySelector('#guide-search');
  const treeEl = document.querySelector('#guide-tree');
  const crumbEl = document.querySelector('#guide-breadcrumb');
  const articleEl = document.querySelector('#guide-article');
  const pagerEl = document.querySelector('#guide-pager');
  const mobileTitleEl = document.querySelector('#guide-mobile-current');
  const mobilePrevBtn = document.querySelector('#guide-mobile-prev');
  const mobileNextBtn = document.querySelector('#guide-mobile-next');
  const langSwitch = document.querySelector('.header .language');

  // Lightbox dialog
  const lightbox = document.createElement('dialog');
  lightbox.className = 'guide-lightbox';
  const lbClose = document.createElement('button');
  lbClose.type = 'button';
  lbClose.textContent = '×';
  lbClose.setAttribute('aria-label', I18N.close);
  const lbImg = document.createElement('img');
  const lbCap = document.createElement('p');
  lightbox.append(lbClose, lbImg, lbCap);
  document.body.append(lightbox);
  lbClose.addEventListener('click', () => lightbox.close());
  lightbox.addEventListener('click', (e) => { if (e.target === lightbox) lightbox.close(); });

  let sections = [];
  let flatPages = [];
  let currentPath = '';
  const mdCache = new Map();

  function openDrawer() {
    sidebar.classList.add('open');
    backdrop.classList.add('open');
    tocBtn?.setAttribute('aria-expanded', 'true');
  }
  function closeDrawer() {
    sidebar.classList.remove('open');
    backdrop.classList.remove('open');
    tocBtn?.setAttribute('aria-expanded', 'false');
  }
  tocBtn?.addEventListener('click', openDrawer);
  drawerClose?.addEventListener('click', closeDrawer);
  backdrop?.addEventListener('click', closeDrawer);
  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeDrawer();
  });

  function escHtml(s) {
    return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  function resolveRelativeUrl(baseFilePath, relUrl) {
    if (/^https?:\/\//i.test(relUrl) || relUrl.startsWith('mailto:') || relUrl.startsWith('#')) {
      return relUrl;
    }
    const baseDir = baseFilePath.includes('/') ? baseFilePath.slice(0, baseFilePath.lastIndexOf('/') + 1) : '';
    const u = new URL(relUrl, `https://local.invalid/docs/${lang}/${baseDir}`);
    // Convert /docs/... to ../docs/...
    return '..' + u.pathname;
  }

  function renderInline(raw, currentFile) {
    let s = escHtml(raw);
    // Inline code first (protect content)
    const codes = [];
    s = s.replace(/`([^`]+)`/g, (_, c) => {
      codes.push(`<code>${c}</code>`);
      return `\u0000CODE${codes.length - 1}\u0000`;
    });
    // Images inside inline (rare, usually block)
    s = s.replace(/!\[([^\]]*)\]\(([^)]+)\)/g, (_, alt, url) => {
      const src = resolveRelativeUrl(currentFile, url.trim());
      return `<img src="${escHtml(src)}" alt="${alt}" loading="lazy">`;
    });
    // Links
    s = s.replace(/\[([^\]]+)\]\(([^)]+)\)/g, (_, label, url) => {
      const trimmed = url.trim();
      if (/^https?:\/\//i.test(trimmed)) {
        return `<a href="${escHtml(trimmed)}" target="_blank" rel="noopener noreferrer">${label}</a>`;
      }
      if (trimmed.endsWith('.md')) {
        const baseDir = currentFile.includes('/') ? currentFile.slice(0, currentFile.lastIndexOf('/') + 1) : '';
        const resolved = new URL(trimmed, `https://local.invalid/${baseDir}`).pathname.replace(/^\//, '');
        return `<a href="#${escHtml(resolved)}" data-md-link="${escHtml(resolved)}">${label}</a>`;
      }
      return `<a href="${escHtml(trimmed)}">${label}</a>`;
    });
    // Bold + Italic
    s = s.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    s = s.replace(/\*([^*]+)\*/g, '<em>$1</em>');
    // Restore inline code
    s = s.replace(/\u0000CODE(\d+)\u0000/g, (_, idx) => codes[Number(idx)]);
    return s;
  }

  function renderMarkdown(mdText, currentFile) {
    const lines = mdText.replace(/\r\n?/g, '\n').split('\n');
    const out = [];
    let i = 0;

    function isTableSep(line) {
      return /^\s*\|?(\s*:?-{3,}:?\s*\|)+\s*:?-{3,}:?\s*\|?\s*$/.test(line);
    }
    function splitRow(line) {
      let t = line.trim();
      if (t.startsWith('|')) t = t.slice(1);
      if (t.endsWith('|')) t = t.slice(0, -1);
      return t.split('|').map((c) => c.trim());
    }

    while (i < lines.length) {
      const line = lines[i];

      // Blank line
      if (!line.trim()) { i++; continue; }

      // Fenced code block
      if (/^```/.test(line.trim())) {
        const buf = [];
        i++;
        while (i < lines.length && !/^```/.test(lines[i].trim())) {
          buf.push(lines[i]);
          i++;
        }
        i++;
        out.push(`<pre><code>${escHtml(buf.join('\n'))}</code></pre>`);
        continue;
      }

      // Headings
      const hm = line.match(/^(#{1,4})\s+(.+)$/);
      if (hm) {
        const lvl = hm[1].length;
        out.push(`<h${lvl}>${renderInline(hm[2].trim(), currentFile)}</h${lvl}>`);
        i++;
        continue;
      }

      // Standalone Image line -> figure with zoom
      const im = line.trim().match(/^!\[([^\]]*)\]\(([^)]+)\)$/);
      if (im) {
        const alt = im[1].trim();
        const src = resolveRelativeUrl(currentFile, im[2].trim());
        out.push(
          `<figure class="md-figure"><img src="${escHtml(src)}" alt="${escHtml(alt)}" loading="lazy" data-zoom-src="${escHtml(src)}"><figcaption><span>${escHtml(alt)}</span><span class="zoom-hint">${I18N.zoomHint}</span></figcaption></figure>`
        );
        i++;
        continue;
      }

      // Blockquote
      if (/^\s*>\s?/.test(line)) {
        const qLines = [];
        while (i < lines.length && /^\s*>\s?/.test(lines[i])) {
          qLines.push(lines[i].replace(/^\s*>\s?/, ''));
          i++;
        }
        const html = qLines.map((l) => renderInline(l.replace(/\s{2}$/, ''), currentFile)).join('<br>');
        out.push(`<blockquote><p>${html}</p></blockquote>`);
        continue;
      }

      // GFM Table
      if (line.includes('|') && i + 1 < lines.length && isTableSep(lines[i + 1])) {
        const headers = splitRow(line);
        i += 2;
        const rows = [];
        while (i < lines.length && lines[i].trim() && lines[i].includes('|')) {
          rows.push(splitRow(lines[i]));
          i++;
        }
        const thead = `<thead><tr>${headers.map((h) => `<th>${renderInline(h, currentFile)}</th>`).join('')}</tr></thead>`;
        const tbody = `<tbody>${rows.map((r) => `<tr>${headers.map((_, idx) => `<td>${renderInline(r[idx] || '', currentFile)}</td>`).join('')}</tr>`).join('')}</tbody>`;
        out.push(`<div class="md-table-wrap"><table>${thead}${tbody}</table></div>`);
        continue;
      }

      // Unordered list
      if (/^\s*[-*]\s+/.test(line)) {
        const items = [];
        while (i < lines.length && /^\s*[-*]\s+/.test(lines[i])) {
          items.push(lines[i].replace(/^\s*[-*]\s+/, ''));
          i++;
        }
        out.push(`<ul>${items.map((it) => `<li>${renderInline(it, currentFile)}</li>`).join('')}</ul>`);
        continue;
      }

      // Ordered list
      if (/^\s*\d+\.\s+/.test(line)) {
        const items = [];
        while (i < lines.length && /^\s*\d+\.\s+/.test(lines[i])) {
          items.push(lines[i].replace(/^\s*\d+\.\s+/, ''));
          i++;
        }
        out.push(`<ol>${items.map((it) => `<li>${renderInline(it, currentFile)}</li>`).join('')}</ol>`);
        continue;
      }

      // Horizontal rule
      if (/^\s*---+\s*$/.test(line)) {
        out.push('<hr>');
        i++;
        continue;
      }

      // Paragraph
      const pLines = [];
      while (
        i < lines.length &&
        lines[i].trim() &&
        !/^(#{1,4})\s+/.test(lines[i]) &&
        !/^\s*>\s?/.test(lines[i]) &&
        !/^\s*[-*]\s+/.test(lines[i]) &&
        !/^\s*\d+\.\s+/.test(lines[i]) &&
        !/^```/.test(lines[i].trim()) &&
        !/^!\[([^\]]*)\]\(([^)]+)\)$/.test(lines[i].trim()) &&
        !(lines[i].includes('|') && i + 1 < lines.length && isTableSep(lines[i + 1]))
      ) {
        pLines.push(lines[i].trim());
        i++;
      }
      out.push(`<p>${renderInline(pLines.join(' '), currentFile)}</p>`);
    }

    return out.join('\n');
  }

  function parseSummary(text) {
    const secs = [];
    const flat = [];
    let cur = null;
    for (const raw of text.replace(/\r\n?/g, '\n').split('\n')) {
      const hm = raw.match(/^##\s+(.+)$/);
      if (hm) {
        cur = { title: hm[1].trim(), items: [] };
        secs.push(cur);
        continue;
      }
      const lm = raw.match(/^\s*[-*]\s+\[([^\]]+)\]\(([^)]+)\)/);
      if (lm && cur) {
        const item = { title: lm[1].trim(), path: lm[2].trim(), section: cur.title };
        cur.items.push(item);
        flat.push(item);
      }
    }
    return { secs, flat };
  }

  function renderTree(filterQuery = '') {
    const q = filterQuery.trim().toLowerCase();
    treeEl.innerHTML = '';
    let matchedCount = 0;

    for (const sec of sections) {
      const items = q
        ? sec.items.filter((it) => it.title.toLowerCase().includes(q) || sec.title.toLowerCase().includes(q))
        : sec.items;
      if (!items.length) continue;
      matchedCount += items.length;

      const det = document.createElement('details');
      det.className = 'guide-group';
      const hasActive = items.some((it) => it.path === currentPath);
      if (q || hasActive) det.open = true;

      const sum = document.createElement('summary');
      sum.textContent = sec.title;
      det.append(sum);

      const list = document.createElement('div');
      list.className = 'guide-group-links';
      for (const it of items) {
        const a = document.createElement('a');
        a.href = `#${it.path}`;
        a.textContent = it.title;
        if (it.path === currentPath) a.setAttribute('aria-current', 'page');
        a.addEventListener('click', (e) => {
          e.preventDefault();
          navigateTo(it.path);
          closeDrawer();
        });
        list.append(a);
      }
      det.append(list);
      treeEl.append(det);
    }

    if (!matchedCount) {
      const empty = document.createElement('div');
      empty.className = 'guide-empty-search';
      empty.textContent = I18N.noMatch;
      treeEl.append(empty);
    }
  }

  function resolveHashToPath(hashStr) {
    const raw = decodeURIComponent((hashStr || '').replace(/^#/, '')).trim();
    if (!raw) return flatPages[0]?.path || '';
    if (LEGACY_MAP[raw]) return LEGACY_MAP[raw];
    if (flatPages.some((p) => p.path === raw)) return raw;
    return flatPages[0]?.path || '';
  }

  function updatePager(idx) {
    const prev = idx > 0 ? flatPages[idx - 1] : null;
    const next = idx >= 0 && idx < flatPages.length - 1 ? flatPages[idx + 1] : null;

    if (mobilePrevBtn) {
      mobilePrevBtn.disabled = !prev;
      mobilePrevBtn.onclick = () => prev && navigateTo(prev.path);
    }
    if (mobileNextBtn) {
      mobileNextBtn.disabled = !next;
      mobileNextBtn.onclick = () => next && navigateTo(next.path);
    }

    pagerEl.innerHTML = '';
    if (prev) {
      const a = document.createElement('a');
      a.className = 'prev';
      a.href = `#${prev.path}`;
      a.innerHTML = `<small>${I18N.prev}</small><strong>${escHtml(prev.title)}</strong>`;
      a.addEventListener('click', (e) => { e.preventDefault(); navigateTo(prev.path); });
      pagerEl.append(a);
    } else {
      const sp = document.createElement('span');
      sp.className = 'spacer';
      pagerEl.append(sp);
    }
    if (next) {
      const a = document.createElement('a');
      a.className = 'next';
      a.href = `#${next.path}`;
      a.innerHTML = `<small>${I18N.next}</small><strong>${escHtml(next.title)}</strong>`;
      a.addEventListener('click', (e) => { e.preventDefault(); navigateTo(next.path); });
      pagerEl.append(a);
    }
  }

  async function loadPage(path, scrollTop = true) {
    const idx = flatPages.findIndex((p) => p.path === path);
    const meta = idx >= 0 ? flatPages[idx] : flatPages[0];
    if (!meta) return;

    currentPath = meta.path;
    renderTree(searchInput.value);
    updatePager(idx);

    // Sync language switch link with current doc hash
    if (langSwitch) {
      const other = isKo ? 'en' : 'ko';
      langSwitch.href = `../${other}/guide.html#${currentPath}`;
    }

    if (mobileTitleEl) mobileTitleEl.textContent = meta.title;
    crumbEl.innerHTML = `<span class="crumb-sec">${escHtml(meta.section)}</span><span class="sep">›</span><span>${escHtml(meta.title)}</span>`;

    articleEl.innerHTML = `<div class="guide-loading">${I18N.loading}</div>`;

    try {
      let md = mdCache.get(currentPath);
      if (!md) {
        const res = await fetch(`${docsBase}${currentPath}`);
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        md = await res.text();
        mdCache.set(currentPath, md);
      }
      articleEl.innerHTML = `<div class="md-body">${renderMarkdown(md, currentPath)}</div>`;
      // Wire image lightbox clicks & internal md links
      articleEl.querySelectorAll('img[data-zoom-src]').forEach((img) => {
        img.addEventListener('click', () => {
          lbImg.src = img.dataset.zoomSrc;
          lbImg.alt = img.alt;
          lbCap.textContent = img.alt;
          lightbox.showModal();
        });
      });
      articleEl.querySelectorAll('a[data-md-link]').forEach((a) => {
        a.addEventListener('click', (e) => {
          e.preventDefault();
          navigateTo(a.dataset.mdLink);
        });
      });
      if (scrollTop) window.scrollTo({ top: 0, behavior: 'instant' });
    } catch (err) {
      articleEl.innerHTML = `<div class="guide-error">${I18N.loadError}</div>`;
    }
  }

  function navigateTo(path) {
    const nextHash = `#${path}`;
    if (location.hash !== nextHash) {
      history.pushState(null, '', nextHash);
    }
    loadPage(path, true);
  }

  searchInput?.setAttribute('placeholder', I18N.searchPlaceholder);
  searchInput?.addEventListener('input', () => renderTree(searchInput.value));
  window.addEventListener('hashchange', () => {
    const p = resolveHashToPath(location.hash);
    if (p && p !== currentPath) loadPage(p, true);
  });

  // Bootstrap from SUMMARY.md
  (async () => {
    try {
      const res = await fetch(summaryUrl);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const text = await res.text();
      const parsed = parseSummary(text);
      sections = parsed.secs;
      flatPages = parsed.flat;
      const initial = resolveHashToPath(location.hash);
      await loadPage(initial, false);
    } catch (err) {
      articleEl.innerHTML = `<div class="guide-error">${I18N.loadError}</div>`;
    }
  })();
})();
