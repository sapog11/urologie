/*
 * Da Vinci-style sheet behind the page: old parchment and ink drawings.
 *
 * The paper itself is a seamless tile on <body> (css/style.css). On top of it
 * this script lays faint ink drawings (assets/img/decor/*.webp, ink on
 * transparent) along the edges of the sections: engravings of the Versius
 * robot, its console, arms, hands and instruments, one sheet per section, the
 * urinary system by the areas list, and Prague under the contacts. Tall sections get a second drawing on the other
 * side so the long doctor block is not bare.
 *
 * Phones matter most: every section gets a drawing there too, smaller, with
 * a corner peeking in from the edge so it never sits under the text column.
 * Images load lazily; nothing here takes clicks.
 */
(function () {
  'use strict';
  var base = (document.querySelector('script[src*="decor.js"]').getAttribute('src').indexOf('../') === 0) ? '../' : '';
  var DIR = base + 'assets/img/decor/';

  // natural widths of the desktop files, so each drawing is scaled from its own size
  var NAT = {
    robot: 507, konzole: 352, rameno: 378, ruce: 378, nastroje: 557, operace: 484, manipulator: 560,
    kruh: 184, system: 560, nastroje2: 350, vitruvius: 151, kidneys: 620, prague: 900, panorama: 1100,
    mechyr: 760, uroskopie: 760
  };
  // first drawing of a section, by id
  var BY_SECTION = {
    doctor: 'robot', about: 'system', visit: 'uroskopie', areas: 'kidneys',
    sti: 'nastroje2', services: 'mechyr', news: 'operace', why: 'nastroje', faq: 'manipulator'
  };
  // everything else, and the second drawing of tall sections, comes from here
  var VERSIUS = ['manipulator', 'rameno', 'ruce', 'nastroje', 'operace', 'system', 'nastroje2', 'konzole', 'robot'];
  var EXTRA = { faq: 'kruh', doctor: 'manipulator', services: 'nastroje2' };

  var style = document.createElement('style');
  style.textContent =
    '.mc-decor{position:absolute;left:0;top:0;width:100%;pointer-events:none;overflow:hidden;z-index:0}' +
    '.mc-decor img{position:absolute;height:auto;max-width:none;opacity:.3;mix-blend-mode:multiply;' +
    '-webkit-mask-image:radial-gradient(ellipse at center,#000 55%,transparent 78%);mask-image:radial-gradient(ellipse at center,#000 55%,transparent 78%)}' +
    '.mc-decor img.mc-decor__city{opacity:.32;-webkit-mask-image:linear-gradient(to bottom,transparent,#000 30%);mask-image:linear-gradient(to bottom,transparent,#000 30%)}' +
    // the same skyline opening the page: it fades downward instead of upward
    '.mc-decor img.mc-decor__city--top{opacity:.3;-webkit-mask-image:linear-gradient(to bottom,#000 40%,transparent);mask-image:linear-gradient(to bottom,#000 40%,transparent)}' +
    '.container{position:relative;z-index:1}' +
    '@media (max-width:767px){.mc-decor img{opacity:.28}.mc-decor img.mc-decor__city{opacity:.5}.mc-decor img.mc-decor__city--top{opacity:.38}}';
  document.head.appendChild(style);

  var layer = document.createElement('div');
  layer.className = 'mc-decor';
  layer.setAttribute('aria-hidden', 'true');
  document.body.appendChild(layer);

  function add(name, top, width, side, offset, cls) {
    var mobile = window.innerWidth < 768;
    var img = document.createElement('img');
    img.alt = '';
    img.loading = 'lazy';
    img.decoding = 'async';
    // Prague keeps the full-size plate even on phones: the small file is 380px
    // wide and the skyline dissolves into noise at that size.
    var small = mobile && name !== 'prague' && name !== 'panorama';
    img.src = DIR + name + (small ? '-s' : '') + '.webp';
    if (cls) img.className = cls;
    img.style.width = width + 'px';
    img.style.top = Math.round(top) + 'px';
    if (side === 'center') img.style.left = Math.round((window.innerWidth - width) / 2) + 'px';
    else img.style[side] = Math.round(-width * offset) + 'px';
    layer.appendChild(img);
  }

  function place() {
    var mobile = window.innerWidth < 768;
    var vw = window.innerWidth;
    var docH = document.documentElement.scrollHeight;
    layer.style.height = docH + 'px';
    layer.innerHTML = '';

    var sections = Array.prototype.slice.call(document.querySelectorAll('main section')).filter(function (s) {
      if (s.offsetHeight < 200 || s.classList.contains('hero') || s.id === 'hero' || s.id === 'alphamale') return false;
      // no ink on dark sections: it would read as dirt, not as an engraving
      var m = getComputedStyle(s).backgroundColor.match(/\d+/g);
      if (m && m.length >= 3 && (m.length < 4 || +m[3] > 0) && (+m[0] * 0.299 + +m[1] * 0.587 + +m[2] * 0.114) < 140) return false;
      return true;
    });

    // The page opens on one sheet drawn for it: Prague across the left, the
    // urinary system plate on the right, in the same hand.
    var opening = false;
    if (sections.length) {
      var ftop = sections[0].getBoundingClientRect().top + window.scrollY;
      var pw = mobile ? Math.round(vw * 1.25) : Math.round(vw * 1.02);
      add('panorama', ftop - (mobile ? 0 : 40), pw, 'center', 0, 'mc-decor__city--top');
      opening = true; // this sheet стоит там, где иначе легла бы гравюра секции
    }

    var spare = 0;
    sections.forEach(function (sec, i) {
      var left = i % 2 === 0;
      var r = sec.getBoundingClientRect();
      var top = r.top + window.scrollY;
      var name = BY_SECTION[sec.id] || VERSIUS[spare++ % VERSIUS.length];
      var w = mobile ? Math.round(vw * 0.8) : Math.round(Math.min(NAT[name] * 1.5, 760, vw * 0.42));
      // half off the edge on desktop, a corner peeking in on phones
      if (!(i === 0 && opening)) {
        add(name, top + Math.min(40, r.height * 0.1), w, left ? 'left' : 'right', mobile ? 0.3 : 0.3);
      }

      // tall sections: a second drawing lower down, on the other side
      var step = mobile ? 1100 : 1300;
      for (var y = step; y < r.height - 300; y += step) {
        var extra = (y === step && EXTRA[sec.id]) || VERSIUS[spare++ % VERSIUS.length];
        var w2 = mobile ? Math.round(vw * 0.75) : Math.round(Math.min(NAT[extra] * 1.4, 700, vw * 0.4));
        left = !left;
        add(extra, top + y, w2, left ? 'left' : 'right', mobile ? 0.32 : 0.3);
      }
    });

    // Prague along the bottom, under the contacts
    var footer = document.querySelector('footer');
    if (footer) {
      var cw = mobile ? Math.round(vw * 1.35) : Math.min(1100, vw * 0.8);
      var ch = cw * 471 / 900;
      var bottom = footer.getBoundingClientRect().bottom + window.scrollY;
      add('prague', bottom - ch, cw, 'center', 0, 'mc-decor__city');
    }
  }

  var t;
  function later() { clearTimeout(t); t = setTimeout(place, 250); }
  if (document.readyState === 'complete') place(); else window.addEventListener('load', place);
  window.addEventListener('resize', later);
  // the news strip and other late content change the page height
  if ('ResizeObserver' in window) new ResizeObserver(later).observe(document.body);
})();
