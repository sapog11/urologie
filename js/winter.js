/*
 * Winter: slow snowfall over the page from 1 December to 10 January.
 *
 * The flakes are drawn like the rest of the site — six-armed crystals as in a
 * notebook sketch — pale with a thin sepia edge, so they read both on the
 * parchment and on the dark green first screen (plain white dots vanish on
 * the paper). A fixed canvas under nothing clickable; few flakes on phones;
 * stops when the tab is hidden; off for anyone who asked for reduced motion.
 *
 * Next season it switches itself on again; to turn it off, drop the
 * <script src="…/js/winter.js"> line from the pages.
 */
(function () {
  'use strict';
  var now = new Date();
  var m = now.getMonth(), d = now.getDate();
  var season = m === 11 || (m === 0 && d <= 10);
  if (!season) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var canvas = document.createElement('canvas');
  canvas.setAttribute('aria-hidden', 'true');
  canvas.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:900';
  document.body.appendChild(canvas);
  var ctx = canvas.getContext('2d');
  var dpr = Math.min(window.devicePixelRatio || 1, 2);
  var W = 0, H = 0, flakes = [];

  function size() {
    W = window.innerWidth; H = window.innerHeight;
    canvas.width = W * dpr; canvas.height = H * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var want = W < 768 ? 22 : 46;
    while (flakes.length < want) flakes.push(make(true));
    flakes.length = want;
  }
  function make(anywhere) {
    var r = 3 + Math.random() * 6;
    return {
      x: Math.random() * W, y: anywhere ? Math.random() * H : -20,
      r: r, vy: 0.25 + r * 0.06 + Math.random() * 0.2,
      sway: Math.random() * Math.PI * 2, swaySpeed: 0.004 + Math.random() * 0.008,
      rot: Math.random() * Math.PI, vr: (Math.random() - 0.5) * 0.01,
      a: 0.55 + Math.random() * 0.4
    };
  }
  function crystal(f) {
    ctx.save();
    ctx.translate(f.x, f.y);
    ctx.rotate(f.rot);
    ctx.globalAlpha = f.a;
    ctx.lineCap = 'round';
    for (var pass = 0; pass < 2; pass++) {
      // sepia edge under, pale stroke over
      ctx.strokeStyle = pass ? 'rgba(255,253,246,0.95)' : 'rgba(90,62,30,0.35)';
      ctx.lineWidth = pass ? 1.1 : 2.4;
      for (var i = 0; i < 6; i++) {
        ctx.rotate(Math.PI / 3);
        ctx.beginPath();
        ctx.moveTo(0, 0); ctx.lineTo(0, -f.r);
        ctx.moveTo(0, -f.r * 0.55); ctx.lineTo(f.r * 0.28, -f.r * 0.8);
        ctx.moveTo(0, -f.r * 0.55); ctx.lineTo(-f.r * 0.28, -f.r * 0.8);
        ctx.stroke();
      }
    }
    ctx.restore();
  }
  var running = true;
  function frame() {
    if (!running) return;
    ctx.clearRect(0, 0, W, H);
    for (var i = 0; i < flakes.length; i++) {
      var f = flakes[i];
      f.sway += f.swaySpeed;
      f.x += Math.sin(f.sway) * 0.35;
      f.y += f.vy;
      f.rot += f.vr;
      if (f.y > H + 20) flakes[i] = make(false);
      crystal(f);
    }
    requestAnimationFrame(frame);
  }
  document.addEventListener('visibilitychange', function () {
    running = !document.hidden;
    if (running) requestAnimationFrame(frame);
  });
  window.addEventListener('resize', size);
  size();
  requestAnimationFrame(frame);
})();
