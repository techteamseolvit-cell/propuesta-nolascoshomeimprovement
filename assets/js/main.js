(function () {
  var d = document;
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return [].slice.call((c || d).querySelectorAll(s)); };
  d.documentElement.className = d.documentElement.className.replace('no-js', '');

  // header: solid background after scrolling
  var h = $('.hdr');
  function onScroll() { h.classList.toggle('solid', window.scrollY > 40 || h.classList.contains('menu')); }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // mobile menu
  var b = $('.burger'), nav = $('.nav');
  function setMenu(open) {
    nav.classList.toggle('open', open);
    h.classList.toggle('menu', open);
    b.setAttribute('aria-expanded', open);
    d.body.style.overflow = open ? 'hidden' : '';
    onScroll();
  }
  if (b) b.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
  $$('.nav a').forEach(function (a) {
    a.addEventListener('click', function () { if (nav.classList.contains('open')) setMenu(false); });
  });

  // gentle reveal on scroll
  var rv = $$('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    rv.forEach(function (el) { io.observe(el); });
  } else {
    rv.forEach(function (el) { el.classList.add('in'); });
  }

  // video: click to play
  $$('.video').forEach(function (w) {
    var v = $('video', w), p = $('.play', w);
    p.addEventListener('click', function () { w.classList.add('playing'); v.controls = true; v.play(); });
  });

  // gallery filters + lightbox
  var items = $$('.masonry a');
  var lb = $('.lb'), cur = 0, vis = [];
  $$('.filters button').forEach(function (btn) {
    btn.addEventListener('click', function () {
      $$('.filters button').forEach(function (x) { x.setAttribute('aria-pressed', x === btn); });
      var f = btn.getAttribute('data-f');
      items.forEach(function (a) { a.hidden = !(f === 'all' || a.getAttribute('data-cat').split(' ').indexOf(f) > -1); });
    });
  });
  function show(i) {
    vis = items.filter(function (a) { return !a.hidden; });
    if (!vis.length) return;
    cur = (i + vis.length) % vis.length;
    var im = $('img', lb);
    im.src = vis[cur].href;
    im.alt = vis[cur].getAttribute('data-cap') || '';
  }
  if (!items.length) items = $$('.mini a');
  if (lb && items.length) {
    var closeLb = function () { lb.classList.remove('open'); d.body.style.overflow = ''; };
    items.forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        vis = items.filter(function (x) { return !x.hidden; });
        show(vis.indexOf(a));
        lb.classList.add('open');
        d.body.style.overflow = 'hidden';
        $('.x', lb).focus();
      });
    });
    $('.x', lb).onclick = closeLb;
    $('.pv', lb).onclick = function () { show(cur - 1); };
    $('.nx', lb).onclick = function () { show(cur + 1); };
    lb.addEventListener('click', function (e) { if (e.target === lb) closeLb(); });
    d.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') closeLb();
      if (e.key === 'ArrowLeft') show(cur - 1);
      if (e.key === 'ArrowRight') show(cur + 1);
    });
  }

  // forms (demo: opens the mail app; connect to Formspree / Netlify Forms in production)
  $$('form[data-mail]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var g = function (n) { return (f.elements[n] || {}).value || ''; };
      var body = 'Name: ' + g('name') + '\nPhone: ' + g('phone') + '\nEmail: ' + g('email') +
        '\nService: ' + g('service') + '\n\n' + g('message');
      var ok = $('.ok', f);
      if (ok) ok.style.display = 'block';
      window.location.href = 'mailto:' + f.getAttribute('data-mail') +
        '?subject=' + encodeURIComponent('Free estimate request') + '&body=' + encodeURIComponent(body);
    });
  });
})();
