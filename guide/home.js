/* RAFIQ guide home: 3D reveals, the "you are here" bar and the scroll progress line. */
(function () {
  var d = document, rv = d.querySelectorAll('.rv, .fan');
  var here = d.querySelector('.here'), hn = d.querySelector('.here .hn'), ht = d.querySelector('.here .ht'), pg = d.querySelector('.here .pg');

  if (!('IntersectionObserver' in window)) {
    rv.forEach(function (el) { el.classList.add('in'); });
    return;
  }

  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
  rv.forEach(function (el) { io.observe(el); });

  /* the section whose body crosses the line just under the header is the one being viewed */
  var blks = [].slice.call(d.querySelectorAll('.blk')), bar = d.querySelector('.bar-top');
  function update() {
    var line = bar.getBoundingClientRect().bottom + 30, cur = null;
    blks.forEach(function (b) { var r = b.getBoundingClientRect(); if (r.top <= line && r.bottom > line) cur = b; });
    if (cur) { hn.textContent = cur.getAttribute('data-n'); ht.textContent = cur.getAttribute('data-t'); }
    here.classList.toggle('on', !!cur);
    var h = d.documentElement, max = h.scrollHeight - h.clientHeight;
    pg.style.setProperty('--p', max > 0 ? Math.min(1, h.scrollTop / max) : 0);
  }
  var ticking = false;
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; requestAnimationFrame(function () { ticking = false; update(); }); }
  }, { passive: true });
  window.addEventListener('resize', update);
  update();
})();
