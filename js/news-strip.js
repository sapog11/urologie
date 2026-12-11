/*
 * MenCare news strip: the clinic's articles from ZORYX, drawn natively in the
 * site's da Vinci look — cards are sheets of old paper, covers are prints
 * pinned on them.
 *
 * Covers come in every shape (a tall supplement jar, a wide banner, a photo),
 * so they are shown whole (contain) on a paper mount instead of being cropped
 * to 16:9 — the old strip cut the jar in half and the robot photo to a strip.
 *
 * A card opens the article over the page on the same paper, rendered from the
 * article's own text (ZORYX stores light Markdown: **bold**, blank-line
 * paragraphs, bare links), with a booking button and a link to the article
 * in ZORYX for likes and comments.
 *
 * Articles also come from news/articles.json (same shape as the ZORYX API),
 * so a new article can show on the site before it is published in ZORYX.
 * When ZORYX has an article with the same articleId, the ZORYX copy wins.
 *
 * Markup: <div id="mc-news" data-clinic="AAA_mencare_clinic"></div>
 */
(function () {
  'use strict';
  var box = document.getElementById('mc-news');
  if (!box) return;
  var CLINIC = box.getAttribute('data-clinic');
  var page = (document.documentElement.lang || 'cs').slice(0, 2);
  var lang = { cs: 'cs', en: 'en', ru: 'ru', uk: 'uk', pl: 'en', de: 'en' }[page] || 'cs';
  var T = {
    read: { cs: 'Číst', en: 'Read', ru: 'Читать', uk: 'Читати', pl: 'Czytaj', de: 'Lesen' },
    close: { cs: 'Zavřít', en: 'Close', ru: 'Закрыть', uk: 'Закрити', pl: 'Zamknij', de: 'Schließen' },
    book: { cs: 'Objednat se', en: 'Book an appointment', ru: 'Записаться на приём', uk: 'Записатися на прийом', pl: 'Umów wizytę', de: 'Termin buchen' },
    zoryx: { cs: 'Otevřít v ZORYX', en: 'Open in ZORYX', ru: 'Открыть в ZORYX', uk: 'Відкрити в ZORYX', pl: 'Otwórz w ZORYX', de: 'In ZORYX öffnen' }
  };
  function t(k) { return T[k][page] || T[k].cs; }
  // folder of this language's static article pages (news/build.py)
  var DIR = { ru: 'ru', uk: 'ua', cs: 'cs', en: 'en', pl: 'en', de: 'en' }[page] || 'cs';
  // root-absolute: every language page is served from the same site root
  var LOCAL = '/news/articles.json';
  var PAPER = '/assets/img/parchment.webp';

  var INK = '#4a3018';
  var css =
    // Phones get a compact list — thumbnail left, headline right — so two or
    // three articles are on screen at once; from a tablet up the cards open
    // into the tall paper sheets, two then three to a row.
    '.mcn{display:grid;grid-template-columns:1fr;gap:14px;padding:2px 0 6px}' +
    '@media (min-width:760px){.mcn{grid-template-columns:repeat(2,1fr);gap:22px;padding:6px 0 10px}}' +
    '@media (min-width:1100px){.mcn{grid-template-columns:repeat(3,1fr)}}' +
    '.mcn-card{text-decoration:none;display:grid;grid-template-columns:132px 1fr;gap:14px;align-items:center;cursor:pointer;text-align:left;padding:12px;font:inherit;color:' + INK + ';' +
      'background:#f6ecd6 url("' + PAPER + '") repeat;background-size:512px;border:1px solid rgba(74,48,24,.28);border-radius:4px;' +
      'box-shadow:0 1px 0 rgba(255,255,255,.6) inset,0 18px 30px -22px rgba(74,48,24,.55),0 2px 6px rgba(74,48,24,.12);transition:transform .2s,box-shadow .2s}' +
    '.mcn-card:hover{transform:translateY(-3px) rotate(-.3deg);box-shadow:0 22px 34px -22px rgba(74,48,24,.6),0 2px 6px rgba(74,48,24,.14)}' +
    '.mcn-mount{position:relative;aspect-ratio:3/2;background:rgba(255,250,238,.55);border:1px solid rgba(74,48,24,.35);outline:1px solid rgba(74,48,24,.15);outline-offset:3px;padding:6px;display:flex;align-items:center;justify-content:center;margin:3px}' +
    '.mcn-img{position:absolute;inset:6px;width:calc(100% - 12px);height:calc(100% - 12px);object-fit:contain;display:block;filter:sepia(.12) saturate(.92)}' +
    '.mcn-body{padding:0;display:flex;flex-direction:column;gap:5px;min-width:0}' +
    '.mcn-date{font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-size:14px;color:rgba(74,48,24,.75)}' +
    '.mcn-title{font-family:"Cormorant Garamond",Georgia,serif;font-size:20px;line-height:1.15;font-weight:700;color:#2f1e0e;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;margin:0}' +
    '.mcn-text{display:none;font-size:14px;line-height:1.55;color:#4b3b2a;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;margin:0;flex:1}' +
    '.mcn-read{font-size:13px;font-weight:700;color:#113f36;padding-top:2px}' +
    '@media (min-width:760px){' +
      '.mcn-card{display:flex;flex-direction:column;align-items:stretch;padding:14px 14px 18px}' +
      '.mcn-mount{aspect-ratio:3/2}' +
      '.mcn-body{padding:16px 4px 0;gap:8px;flex:1}' +
      '.mcn-date{font-size:15px}' +
      '.mcn-title{font-size:23px;-webkit-line-clamp:2}' +
      '.mcn-text{display:-webkit-box}' +
      '.mcn-read{font-size:14px;border-top:1px solid rgba(74,48,24,.2);padding-top:10px}' +
    '}' +
    // reader
    '.mcn-ov{position:fixed;inset:0;z-index:2147483647;background:rgba(32,22,10,.72);display:flex;justify-content:center;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:16px 10px 40px}' +
    '.mcn-sheet{position:relative;width:100%;max-width:760px;height:max-content;color:' + INK + ';background:#f6ecd6 url("' + PAPER + '") repeat;background-size:512px;border-radius:4px;box-shadow:0 30px 60px -20px rgba(0,0,0,.6);padding:22px 20px 30px}' +
    '@media (min-width:700px){.mcn-sheet{padding:40px 52px 46px}}' +
    '.mcn-x{position:sticky;top:0;float:right;margin:-8px -6px 0 12px;z-index:2;border:1px solid rgba(74,48,24,.35);border-radius:999px;padding:8px 14px;background:#fbf4e4;color:#113f36;font:inherit;font-weight:700;cursor:pointer}' +
    '.mcn-sheet .mcn-mount{aspect-ratio:auto;margin:6px 3px 22px}.mcn-sheet .mcn-img{position:static;width:100%;height:auto;max-height:60vh}' +
    '.mcn-sheet h2{font-family:"Cormorant Garamond",Georgia,serif;font-size:clamp(28px,6vw,40px);line-height:1.1;margin:6px 0 4px;color:#2f1e0e}' +
    '.mcn-art{font-size:16px;line-height:1.7;color:#3b2b1a}.mcn-art p{margin:0 0 14px}.mcn-art strong{color:#2f1e0e}' +
    '.mcn-art p.mcn-h{font-family:"Cormorant Garamond",Georgia,serif;font-size:23px;font-weight:700;margin:24px 0 8px;color:#2f1e0e}' +
    '.mcn-art a{color:#113f36;word-break:break-word}' +
    '.mcn-foot{display:flex;flex-wrap:wrap;gap:12px 18px;align-items:center;margin-top:24px;padding-top:18px;border-top:1px solid rgba(74,48,24,.25)}' +
    '.mcn-book{border:0;border-radius:999px;padding:13px 26px;background:#113f36;color:#fff;font:inherit;font-weight:700;cursor:pointer}' +
    '.mcn-zx{color:#113f36;font-weight:600}';

  function pick(v) {
    if (!v) return '';
    if (typeof v === 'string') return v;
    return v[lang] || v.cs || v.en || v.ru || v.uk || '';
  }
  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function date(iso) {
    try { return new Date(iso).toLocaleDateString(page === 'uk' ? 'uk-UA' : page, { day: 'numeric', month: 'long', year: 'numeric' }); }
    catch (e) { return ''; }
  }
  // ZORYX's light Markdown: **bold**, paragraphs on blank lines, bare links
  function render(md) {
    return String(md || '').split(/\n\s*\n/).map(function (block) {
      var html = esc(block.trim())
        .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
        .replace(/(https?:\/\/[^\s<]+[^\s<.,;:!?)])/g, '<a href="$1" target="_blank" rel="noopener">$1</a>')
        .replace(/\n/g, '<br>');
      // a paragraph that is nothing but bold text reads as a heading
      var heading = /^<strong>[^<]*<\/strong>$/.test(html);
      return '<p' + (heading ? ' class="mcn-h"' : '') + '>' + (heading ? html.replace(/<\/?strong>/g, '') : html) + '</p>';
    }).join('');
  }
  function cover(a) {
    return '<div class="mcn-mount">' + (a.photoUrl ? '<img class="mcn-img" loading="lazy" alt="" src="' + esc(a.photoUrl) + '">' : '') + '</div>';
  }

  var overlay = null;
  function close() {
    if (!overlay) return;
    overlay.remove(); overlay = null;
    document.body.style.overflow = '';
    document.removeEventListener('keydown', onKey);
  }
  function onKey(e) { if (e.key === 'Escape') close(); }
  function open(a) {
    close();
    overlay = document.createElement('div');
    overlay.className = 'mcn-ov';
    overlay.setAttribute('role', 'dialog');
    overlay.setAttribute('aria-modal', 'true');
    overlay.setAttribute('aria-label', pick(a.title));
    overlay.innerHTML = '<article class="mcn-sheet">' +
      '<button class="mcn-x" type="button">✕ ' + t('close') + '</button>' +
      '<span class="mcn-date">' + esc(date(a.createdAt)) + '</span>' +
      '<h2>' + esc(pick(a.title)) + '</h2>' +
      cover(a) +
      '<div class="mcn-art">' + render(pick(a.content) || pick(a.description)) + '</div>' +
      '<div class="mcn-foot"><button class="mcn-book" type="button">🗓 ' + t('book') + '</button>' +
      (a.local ? '' : '<a class="mcn-zx" target="_blank" rel="noopener" href="https://zoryx.app/clinic/articles/' + encodeURIComponent(CLINIC) + '?lang=' + lang + '&article=' + encodeURIComponent(a.articleId) + '">' + t('zoryx') + ' ↗</a>') +
      '</div></article>';
    overlay.querySelector('.mcn-x').addEventListener('click', close);
    overlay.querySelector('.mcn-book').addEventListener('click', function () {
      close();
      var opener = document.querySelector('[data-appointment-btn]');
      if (opener) opener.click();
    });
    overlay.addEventListener('click', function (e) { if (e.target === overlay) close(); });
    document.body.appendChild(overlay);
    document.body.style.overflow = 'hidden';
    document.addEventListener('keydown', onKey);
    overlay.querySelector('.mcn-x').focus();
  }

  function get(url) {
    return fetch(url).then(function (r) { return r.ok ? r.json() : { articles: [] }; }).catch(function () { return { articles: [] }; });
  }

  Promise.all([
    get('https://zoryx.app/api/articles?clinicId=' + encodeURIComponent(CLINIC) + '&limit=12'),
    get(LOCAL)
  ]).then(function (res) {
    var zoryx = res[0].articles || [];
    var seen = {};
    zoryx.forEach(function (a) { seen[a.articleId] = true; });
    var local = (res[1].articles || []).filter(function (a) { return !seen[a.articleId]; });
    local.forEach(function (a) { a.local = true; });
    var list = zoryx.concat(local)
      .filter(function (a) { return pick(a.title); })
      .sort(function (a, b) { return String(b.createdAt).localeCompare(String(a.createdAt)); })
      .slice(0, 6); // two full rows on a wide screen; a phone list that stays short
    var section = box.closest('section');
    if (!list.length) { if (section) section.style.display = 'none'; return; }
    var style = document.createElement('style');
    style.textContent = css;
    document.head.appendChild(style);
    // the serif for titles; until it arrives (or if it never does) Georgia stands in
    var font = document.createElement('link');
    font.rel = 'stylesheet';
    font.href = 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,700;1,500&display=swap';
    document.head.appendChild(font);
    box.className = 'mcn';
    box.innerHTML = list.map(function (a, i) {
      // local articles have their own indexable page; link to it so crawlers follow
      // Статьи живут только на основном домене: филиал ссылается туда, чтобы
      // не плодить одинаковые страницы на двух адресах (дубли в выдаче).
      var base = box.getAttribute('data-article-base') || '';
      var open_ = a.local && a.slug ? '<a class="mcn-card" href="' + base + '/' + DIR + '/articles/' + esc(a.slug) + '.html" data-i="' + i + '">' : '<button class="mcn-card" type="button" data-i="' + i + '">';
      var close_ = a.local && a.slug ? '</a>' : '</button>';
      return open_ + cover(a) +
        '<div class="mcn-body"><span class="mcn-date">' + esc(date(a.createdAt)) + '</span>' +
        '<h3 class="mcn-title">' + esc(pick(a.title)) + '</h3>' +
        '<p class="mcn-text">' + esc(pick(a.description)) + '</p>' +
        '<span class="mcn-read">' + t('read') + ' →</span></div>' + close_;
    }).join('');
    box.querySelectorAll('.mcn-card').forEach(function (c) {
      c.addEventListener('click', function (e) {
        // plain click reads in place; ctrl/cmd-click still opens the article page
        if (e.metaKey || e.ctrlKey || e.shiftKey) return;
        e.preventDefault();
        open(list[+c.getAttribute('data-i')]);
      });
    });
  });

  if (/[?&]book=1\b/.test(location.search)) {
    window.addEventListener('load', function () {
      var opener = document.querySelector('[data-appointment-btn]');
      if (opener) opener.click();
    });
  }
})();
