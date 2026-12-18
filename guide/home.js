/* RAFIQ guide: reveals, header colour per section, progress line, the 3D phone (swipe to change screens, tap to open the real app, tilt)
   and the real app with sample numbers in a full-screen phone. The phone screens play once by
   themselves the first time they come into view. Sections snap into place with CSS alone. */
(function () {
  var d = document, root = d.documentElement, body = d.body, rtl = root.dir === 'rtl';
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var IO = 'IntersectionObserver' in window;
  var each = function (l, f) { Array.prototype.forEach.call(l, f); };
  function once(el, th, f) {
    if (!el) return;
    if (!IO) return f();
    var o = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { o.disconnect(); f(); } }, { threshold: th });
    o.observe(el);
  }

  /* reveal */
  var rvs = d.querySelectorAll('.rv, .fan');
  if (IO) {
    var ro = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); ro.unobserve(e.target); } });
    }, { threshold: 0.12 });
    each(rvs, function (x) { ro.observe(x); });
  } else each(rvs, function (x) { x.classList.add('in'); });

  /* header: light over the cream section, dark elsewhere; gold line shows which of the three you are on */
  var top = d.querySelector('.top'), pg = d.querySelector('.pg'), secs = [].slice.call(d.querySelectorAll('.sec'));
  function mark(i) {
    top.classList.toggle('light', secs[i].dataset.hd === 'light');
    pg.style.transform = 'scaleX(' + ((i + 1) / secs.length).toFixed(3) + ')';
  }
  if (IO) {
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) mark(secs.indexOf(e.target)); });
    }, { rootMargin: '-45% 0px -50% 0px' });
    secs.forEach(function (s) { so.observe(s); });
  }
  mark(0);

  /* ---------- the 3D phone ---------- */
  var tabs = [].slice.call(d.querySelectorAll('.tab')), scrs = d.querySelectorAll('.scr'), descs = d.querySelectorAll('.desc');
  var stage = d.querySelector('.stage'), ph = d.querySelector('.ph3'), hint = d.querySelector('.hint');
  var cur = 0, timer = null;

  function show(i) {
    cur = (i + tabs.length) % tabs.length;
    tabs.forEach(function (t, k) { t.setAttribute('aria-selected', k === cur ? 'true' : 'false'); });
    each(scrs, function (s, k) { s.classList.toggle('on', k === cur); });
    each(descs, function (s, k) { s.classList.toggle('on', k === cur); });
  }
  function clearRun() { tabs.forEach(function (t) { t.classList.remove('run'); }); }
  function stopAuto() { if (timer) { clearTimeout(timer); timer = null; } clearRun(); stage.classList.remove('sway'); }
  function showHint() { hint.classList.add('show'); setTimeout(function () { hint.classList.remove('show'); }, 5000); }
  function runAuto() {
    var k = 0, T = 1900;
    stage.classList.add('sway');
    (function step() {
      clearRun(); show(k); void tabs[k].offsetWidth; tabs[k].classList.add('run'); k++;
      timer = setTimeout(k < tabs.length ? step : function () { timer = null; clearRun(); stage.classList.remove('sway'); show(0); showHint(); }, T);
    })();
  }
  function setTilt(rx, ry) { ph.style.setProperty('--rx', rx + 'deg'); ph.style.setProperty('--ry', ry + 'deg'); }
  function rest() { ph.style.removeProperty('--rx'); ph.style.removeProperty('--ry'); }

  tabs.forEach(function (t) {
    t.addEventListener('click', function () { stopAuto(); hint.classList.remove('show'); show(+t.dataset.i); });
  });

  /* tilt with the mouse */
  var tr = 0;
  stage.addEventListener('pointermove', function (e) {
    if (e.pointerType !== 'mouse' || timer) return;
    var r = stage.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
    cancelAnimationFrame(tr);
    tr = requestAnimationFrame(function () { setTilt((-y * 16).toFixed(2), (x * 28).toFixed(2)); });
  });
  stage.addEventListener('pointerleave', rest);

  /* swipe or tap the phone to change screens */
  var sx = null, sy = 0;
  stage.addEventListener('pointerdown', function (e) { sx = e.clientX; sy = e.clientY; stopAuto(); });
  stage.addEventListener('pointercancel', function () { sx = null; });
  stage.addEventListener('pointerup', function (e) {
    if (sx === null) return;
    var dx = e.clientX - sx, dy = e.clientY - sy; sx = null;
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) show(cur + ((dx < 0) !== rtl ? 1 : -1));
    else if (Math.abs(dx) < 8 && Math.abs(dy) < 8 && e.target.closest('.ph3')) open();  // the phone is the door to the real app
    hint.classList.remove('show');
  });

  ph.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } });

  once(stage, 0.5, function () { if (RM) showHint(); else runAuto(); });

  /* ---------- the real app with sample numbers, in a full-screen phone ---------- */
  var sheet = d.querySelector('.sheet'), liveBtn = d.querySelector('.live'), closeBtn = sheet.querySelector('.x');
  var tourBtn = sheet.querySelector('.tour'), lvbox = sheet.querySelector('.lvbox'), ph4 = sheet.querySelector('.ph4');
  var APP = window.RAFIQ_APP || '../next/', fr = null, wantTour = false;
  sheet.hidden = false;

  /* the app is drawn at iPhone size (390 x 844) and scaled to the screen, before each paint, so it never jumps */
  function fit() { var w = lvbox.clientWidth; if (w) lvbox.style.setProperty('--k', (w / 390).toFixed(4)); }
  if ('ResizeObserver' in window) new ResizeObserver(fit).observe(lvbox); else addEventListener('resize', fit);

  /* keep the tour's scrolling inside the app, so the page behind never moves */
  function tame(w) {
    try {
      var EP = w.Element.prototype, HP = w.HTMLElement.prototype, focus = HP.focus;
      EP.scrollIntoView = function (o) {
        var r = this.getBoundingClientRect(), vh = w.innerHeight, b = o && typeof o === 'object' ? o.block : (o === false ? 'end' : 'start');
        var y = r.top + w.pageYOffset - (b === 'center' ? (vh - r.height) / 2 : b === 'end' ? vh - r.height : 0);
        w.scrollTo({ top: Math.max(0, y), behavior: (o && o.behavior) || 'auto' });
      };
      HP.focus = function (o) { return focus.call(this, Object.assign({}, o, { preventScroll: true })); };
    } catch (e) {}
  }
  function startTour() {
    try { fr.contentWindow.RAFIQ.tour(); } catch (e) {}
  }
  function load() {
    fr = d.createElement('iframe');
    fr.title = 'RAFIQ';
    fr.addEventListener('load', function () {
      tame(fr.contentWindow);
      fit();
      // Let the app's own count-up and entrance settle behind the still
      // screenshot (same numbers), so the swap is invisible.
      setTimeout(function () {
        sheet.classList.add('ready');
        if (wantTour) { wantTour = false; setTimeout(startTour, 350); }
      }, 850);
    });
    fr.src = APP + '?demo=1';
    lvbox.appendChild(fr);
  }
  var lastFocus = null;
  function open() {
    stopAuto(); hint.classList.remove('show');
    lastFocus = d.activeElement;
    fit();
    if (!fr) load();
    root.classList.add('lock');
    sheet.classList.add('open');
    setTimeout(function () { closeBtn.focus({ preventScroll: true }); }, 50);
  }
  function close() {
    sheet.classList.remove('open');
    root.classList.remove('lock');
    if (lastFocus) try { lastFocus.focus({ preventScroll: true }); } catch (e) {}
  }
  liveBtn.addEventListener('click', open);
  closeBtn.addEventListener('click', close);
  addEventListener('keydown', function (e) { if (e.key === 'Escape' && sheet.classList.contains('open')) close(); });
  tourBtn.addEventListener('click', function () {
    if (sheet.classList.contains('ready')) startTour(); else wantTour = true;
  });
  /* a tap on the dark area around the phone closes it */
  sheet.addEventListener('click', function (e) { if (e.target === sheet || e.target.classList.contains('sh-ph')) close(); });
})();

/* the setup video: nothing loads until it is tapped; then it fills the screen and plays */
(function () {
  var d = document, vc = d.querySelector('.vc'), vs = d.querySelector('.vs');
  if (!vc || !vs) return;
  var v = vs.querySelector('video'), x = vs.querySelector('.vx'), last = null;
  vs.hidden = false;
  function isFull() { return d.fullscreenElement || d.webkitFullscreenElement; }
  function open() {
    last = d.activeElement;
    if (!v.getAttribute('src')) v.src = v.getAttribute('data-src');
    vs.classList.add('open');
    d.documentElement.classList.add('vlock');
    try { if (v.ended) v.currentTime = 0; } catch (e) {}
    var p = v.play(); if (p && p.catch) p.catch(function () {});
    /* phones that allow it (Android, iPad) drop the browser bars too; iPhone keeps the full-window player */
    var fs = vs.requestFullscreen || vs.webkitRequestFullscreen;
    if (fs && window.matchMedia && matchMedia('(pointer: coarse)').matches) {
      try { var r = fs.call(vs); if (r && r.catch) r.catch(function () {}); } catch (e) {}
    }
    try { x.focus({ preventScroll: true }); } catch (e) {}
  }
  function close() {
    if (!vs.classList.contains('open')) return;
    v.pause();
    vs.classList.remove('open');
    d.documentElement.classList.remove('vlock');
    var ex = d.exitFullscreen || d.webkitExitFullscreen;
    if (isFull() && ex) { try { var r = ex.call(d); if (r && r.catch) r.catch(function () {}); } catch (e) {} }
    if (last && last.focus) try { last.focus({ preventScroll: true }); } catch (e) {}
  }
  vc.addEventListener('click', open);
  x.addEventListener('click', close);
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && vs.classList.contains('open')) close(); });
  /* leaving the phone's full screen (swipe or back) also closes the player */
  ['fullscreenchange', 'webkitfullscreenchange'].forEach(function (n) {
    d.addEventListener(n, function () { if (!isFull() && vs.classList.contains('open')) close(); });
  });
  v.addEventListener('webkitendfullscreen', close);
})();
