/* RAFIQ guide: reveals, scroll progress, the 3D phone (tap, swipe, tilt, live app) and the calculator.
   The phone screens and the calculator each play once by themselves the first time they come into view. */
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
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    each(rvs, function (x) { ro.observe(x); });
  } else each(rvs, function (x) { x.classList.add('in'); });

  /* scroll progress line + gentle lift of the hero phones (one frame at a time) */
  var pg = d.querySelector('.pg'), fan = d.querySelector('.fan'), s1 = d.querySelector('.s1'), ticking = false;
  function frame() {
    ticking = false;
    var h = root.scrollHeight - innerHeight, y = window.scrollY || root.scrollTop;
    pg.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, y / h) : 0).toFixed(4) + ')';
    if (fan && !RM) fan.style.setProperty('--s', Math.min(1, y / (s1.offsetHeight || 1)).toFixed(3));
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll);
  frame();

  /* ---------- the 3D phone ---------- */
  var tabs = [].slice.call(d.querySelectorAll('.tab')), scrs = d.querySelectorAll('.scr'), descs = d.querySelectorAll('.desc');
  var stage = d.querySelector('.stage'), ph = d.querySelector('.ph3'), hint = d.querySelector('.hint');
  var cur = 0, timer = null, live = false, RX = 4, RY = rtl ? 14 : -14;

  function show(i) {
    cur = (i + tabs.length) % tabs.length;
    tabs.forEach(function (t, k) { t.setAttribute('aria-selected', k === cur ? 'true' : 'false'); });
    each(scrs, function (s, k) { s.classList.toggle('on', k === cur); });
    each(descs, function (s, k) { s.classList.toggle('on', k === cur); });
  }
  function clearRun() { tabs.forEach(function (t) { t.classList.remove('run'); }); }
  function stopAuto() { if (timer) { clearTimeout(timer); timer = null; } clearRun(); stage.classList.remove('sway'); }
  function showHint() { hint.classList.add('show'); setTimeout(function () { hint.classList.remove('show'); }, 4500); }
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
    t.addEventListener('click', function () { stopAuto(); hint.classList.remove('show'); if (live) setLive(false); show(+t.dataset.i); });
  });

  /* tilt with the mouse */
  var tr = 0;
  stage.addEventListener('pointermove', function (e) {
    if (e.pointerType !== 'mouse' || live || timer) return;
    var r = stage.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
    cancelAnimationFrame(tr);
    tr = requestAnimationFrame(function () { setTilt((-y * 16).toFixed(2), (x * 28).toFixed(2)); });
  });
  stage.addEventListener('pointerleave', function () { if (!live) rest(); });

  /* swipe or tap the phone to change screens */
  var sx = null, sy = 0;
  stage.addEventListener('pointerdown', function (e) { if (live) return; sx = e.clientX; sy = e.clientY; stopAuto(); });
  stage.addEventListener('pointercancel', function () { sx = null; });
  stage.addEventListener('pointerup', function (e) {
    if (sx === null || live) return;
    var dx = e.clientX - sx, dy = e.clientY - sy; sx = null;
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) show(cur + ((dx < 0) !== rtl ? 1 : -1));
    else if (Math.abs(dx) < 8 && Math.abs(dy) < 8 && e.target.closest('.ph3')) show(cur + 1);
    hint.classList.remove('show');
  });

  /* the real app with sample numbers, inside the phone */
  var liveBtn = d.querySelector('.live'), lvbox = d.querySelector('.lvbox'), tour = d.querySelector('.tour'), fr = null;
  var APP = window.RAFIQ_APP || '../next/';
  function fit() { if (fr && lvbox.clientWidth) fr.style.transform = 'scale(' + (lvbox.clientWidth / 390).toFixed(4) + ')'; }
  function setLive(on) {
    live = on;
    body.classList.toggle('livemode', on);
    liveBtn.querySelector('.lt').textContent = on ? liveBtn.dataset.off : liveBtn.dataset.on;
    if (on) {
      stopAuto(); hint.classList.remove('show');
      if (!fr) { fr = d.createElement('iframe'); fr.title = 'RAFIQ'; fr.src = APP + '?demo=1'; lvbox.appendChild(fr); }
      setTilt(0, 0);
      requestAnimationFrame(fit); setTimeout(fit, 550);
      if (innerWidth < 960) setTimeout(function () { stage.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'center' }); }, 60);
    } else rest();
  }
  liveBtn.addEventListener('click', function () { setLive(!live); });
  tour.addEventListener('click', function () {
    if (!fr) return;
    try { fr.contentWindow.RAFIQ.tour(); } catch (e) { fr.src = APP + '?demo=1&tour=1'; }
    setTimeout(function () { stage.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'center' }); }, 120);
  });
  addEventListener('resize', fit);
  if (ph) ph.addEventListener('transitionend', fit);

  once(stage, 0.55, function () { if (RM) showHint(); else if (!live) runAuto(); });

  /* ---------- the calculator ---------- */
  var ins = [1, 2, 3].map(function (k) { return d.getElementById('i' + k); });
  var outs = [1, 2, 3].map(function (k) { return d.getElementById('o' + k); });
  var res = d.getElementById('res'), days = d.getElementById('days'), drag = d.querySelector('.drag'), cs = d.querySelector('.cs');
  var shown = 19.1, cr = 0, lastDays = -1, touched = false, auto = 0;
  function paint(x) { x.style.setProperty('--p', ((x.value - x.min) / (x.max - x.min) * 100).toFixed(2) + '%'); }
  function calc(instant) {
    var c = +ins[0].value, b = +ins[1].value, n = +ins[2].value;
    outs[0].textContent = c; outs[1].textContent = b; outs[2].textContent = n;
    ins.forEach(paint);
    var to = Math.max(0, Math.floor((c - b) / n * 10) / 10);
    cancelAnimationFrame(cr);
    if (instant || RM) { shown = to; res.textContent = to.toFixed(1); }
    else {
      var from = shown, t0 = performance.now();
      (function f(t) {
        var p = Math.min(1, (t - t0) / 320), e = 1 - Math.pow(1 - p, 3);
        shown = from + (to - from) * e; res.textContent = shown.toFixed(1);
        if (p < 1) cr = requestAnimationFrame(f); else { shown = to; res.textContent = to.toFixed(1); }
      })(t0);
    }
    if (n !== lastDays) { lastDays = n; var h = ''; for (var k = 0; k < n; k++) h += k ? '<i></i>' : '<i class="t"></i>'; days.innerHTML = h; }
  }
  function placeDrag() {
    var x = ins[0], p = (x.value - x.min) / (x.max - x.min);
    drag.style.left = (x.offsetLeft + 11 + p * (x.offsetWidth - 22)) + 'px';
    drag.style.top = (x.offsetTop - 6) + 'px';
  }
  function hideDrag() { touched = true; cancelAnimationFrame(auto); drag.classList.remove('show'); }
  ins.forEach(function (x) { x.addEventListener('input', function () { calc(false); }); });
  cs.addEventListener('pointerdown', hideDrag);
  ins.forEach(function (x) { x.addEventListener('keydown', hideDrag); });
  calc(true);

  once(cs, 0.6, function () {
    if (touched) return;
    if (RM) { placeDrag(); drag.classList.add('show'); return; }
    var a = 420, b = 860, t0 = performance.now(), D = 2200;
    (function f(t) {
      if (touched) return;
      var p = Math.min(1, (t - t0) / D), e = 0.5 - Math.cos(p * Math.PI * 2) / 2;  /* there and back */
      ins[0].value = Math.round((a + (b - a) * e) / 10) * 10; calc(true);
      if (p < 1) auto = requestAnimationFrame(f);
      else { ins[0].value = a; calc(true); placeDrag(); drag.classList.add('show'); setTimeout(function () { drag.classList.remove('show'); }, 6000); }
    })(t0);
  });
  addEventListener('resize', function () { if (drag.classList.contains('show')) placeDrag(); });
})();
