/* Nolasco's Home Improvement — interactions (vanilla JS, no dependencies) */
(() => {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(hover:hover) and (pointer:fine)').matches;

  /* ---- Header: scrolled / hide on scroll down / progress / to-top ---- */
  const header = $('.site-header'), bar = $('.progress i'), toTop = $('.to-top');
  let lastY = 0, ticking = false;
  const onScroll = () => {
    const y = scrollY, max = document.documentElement.scrollHeight - innerHeight;
    header.classList.toggle('scrolled', y > 30);
    header.classList.toggle('hide', y > lastY && y > 500 && !document.body.classList.contains('menu-open'));
    if (bar) bar.style.transform = `scaleX(${max > 0 ? y / max : 0})`;
    toTop && toTop.classList.toggle('show', y > 900);
    lastY = y; ticking = false;
    updateProcess(); parallax();
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  toTop && toTop.addEventListener('click', () => scrollTo({ top: 0, behavior: 'smooth' }));

  /* ---- Mobile drawer ---- */
  const burger = $('.burger');
  if (burger) {
    const toggle = (open) => {
      document.body.classList.toggle('menu-open', open);
      burger.setAttribute('aria-expanded', open);
      document.body.style.overflow = open ? 'hidden' : '';
    };
    burger.addEventListener('click', () => toggle(!document.body.classList.contains('menu-open')));
    $$('.drawer a').forEach(a => a.addEventListener('click', () => toggle(false)));
    addEventListener('keydown', e => e.key === 'Escape' && toggle(false));
  }

  /* ---- Page transition ---- */
  $$('a[href]').forEach(a => {
    const h = a.getAttribute('href');
    if (!h || h.startsWith('#') || h.startsWith('http') || h.startsWith('tel:') || h.startsWith('mailto:') || a.target) return;
    a.addEventListener('click', e => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || reduce) return;
      const same = h.split('#')[0] === '' || h.split('#')[0] === location.pathname.split('/').pop();
      if (same) return;
      e.preventDefault(); document.body.classList.add('leaving');
      setTimeout(() => (location.href = h), 200);
    });
  });
  addEventListener('pageshow', e => e.persisted && document.body.classList.remove('leaving'));

  /* ---- Reveal on scroll ---- */
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: .14, rootMargin: '0px 0px -6% 0px' });
  $$('[data-reveal]').forEach(el => io.observe(el));

  /* ---- Counters ---- */
  const cio = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; cio.unobserve(e.target);
    const el = e.target, end = parseFloat(el.dataset.count), dec = (el.dataset.count.split('.')[1] || '').length;
    if (reduce) { el.textContent = end.toFixed(dec); return; }
    const t0 = performance.now(), dur = 1800;
    const tick = t => { const p = Math.min(1, (t - t0) / dur), k = 1 - Math.pow(1 - p, 4); el.textContent = (end * k).toFixed(dec); p < 1 && requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  }), { threshold: .6 });
  $$('[data-count]').forEach(el => cio.observe(el));

  /* ---- Google Reviews widget (Trustindex look): columns, slider, read more ---- */
  $$('.ti-widget').forEach(w => {
    const box = $('.ti-widget-container', w), wrap = $('.ti-reviews-container-wrapper', w), items = $$('.ti-review-item', w);
    if (!box || !wrap || !items.length) return;
    const prev = $('.ti-prev', w), next = $('.ti-next', w), dot = $('.ti-controls-line .dot', w);
    let idx = 0, timer;
    const cols = () => Math.max(1, Math.min(10, Math.floor(w.clientWidth / 275)));
    const visible = () => { const n = cols(); return n <= 2 ? 1 : n - 1; };
    const go = n => {
      const max = Math.max(0, items.length - visible());
      idx = n > max ? 0 : n < 0 ? max : n;
      items.forEach(it => (it.style.transform = 'translateX(' + (-idx * 100) + '%)'));
      if (dot) { const wd = 100 / Math.max(1, max + 1); dot.style.width = wd + '%'; dot.style.left = (idx * wd) + '%'; }
    };
    const layout = () => { box.className = box.className.replace(/ti-col-\d+/g, '').trim() + ' ti-col-' + cols(); go(idx); };
    const play = () => { clearInterval(timer); if (!reduce) timer = setInterval(() => go(idx + 1), 6000); };
    next && next.addEventListener('click', () => { go(idx + 1); play(); });
    prev && prev.addEventListener('click', () => { go(idx - 1); play(); });
    w.addEventListener('mouseenter', () => clearInterval(timer)); w.addEventListener('mouseleave', play);
    let sx = null;
    wrap.addEventListener('pointerdown', e => (sx = e.clientX));
    wrap.addEventListener('pointerup', e => { if (sx !== null && Math.abs(e.clientX - sx) > 40) { go(idx + (e.clientX < sx ? 1 : -1)); play(); } sx = null; });
    items.forEach(it => {
      const txt = $('.ti-review-content', it), more = $('.ti-read-more', it);
      if (!txt || !more) return;
      const fit = () => {
        const open = !!txt.dataset.open;
        more.innerHTML = (open || txt.scrollHeight > txt.clientHeight + 2) ? '<span>' + (open ? more.dataset.collapseText : more.dataset.openText) + '</span>' : '';
      };
      more.addEventListener('click', () => {
        if (txt.dataset.open) { delete txt.dataset.open; txt.style.height = ''; txt.style.webkitLineClamp = ''; }
        else { txt.dataset.open = '1'; txt.style.webkitLineClamp = 'unset'; txt.style.height = txt.scrollHeight + 'px'; }
        fit();
      });
      fit(); addEventListener('resize', () => { if (!txt.dataset.open) fit(); });
    });
    addEventListener('resize', layout); layout(); play();
  });

  /* parallax for [data-par] */
  const pars = $$('[data-par]');
  function parallax() {
    if (reduce) return;
    pars.forEach(el => { const r = el.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return;
      el.style.transform = `translateY(${(r.top + r.height / 2 - innerHeight / 2) * parseFloat(el.dataset.par)}px)`; });
  }

  /* ---- Service panels (accordion) ---- */
  const panels = $$('.panel');
  if (panels.length) {
    const act = p => panels.forEach(x => { x.classList.toggle('active', x === p); x.setAttribute('aria-expanded', x === p); });
    panels.forEach(p => {
      p.addEventListener('mouseenter', () => fine && matchMedia('(min-width:1081px)').matches && act(p));
      p.addEventListener('click', e => { if (e.target.closest('a')) return; act(p); });
      p.addEventListener('focus', () => act(p));
    });
  }

  /* ---- Process timeline ---- */
  const proc = $('.steps');
  function updateProcess() {
    if (!proc) return;
    const r = proc.getBoundingClientRect(), mid = innerHeight * .55;
    const p = Math.max(0, Math.min(1, (mid - r.top) / r.height));
    proc.style.setProperty('--p', (p * 100) + '%');
    $$('.step', proc).forEach(s => { const sr = s.getBoundingClientRect(); s.classList.toggle('on', sr.top < mid + 40); });
  }

  /* ---- Draggable scrollers + arrows ---- */
  $$('.scroller,.rev-track').forEach(sc => {
    let down = false, sx = 0, sl = 0, moved = false;
    sc.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') return; down = true; moved = false; sx = e.clientX; sl = sc.scrollLeft; });
    addEventListener('pointermove', e => { if (!down) return; const dx = e.clientX - sx; if (Math.abs(dx) > 4) { moved = true; sc.classList.add('drag'); } sc.scrollLeft = sl - dx; });
    addEventListener('pointerup', () => { down = false; sc.classList.remove('drag'); });
    sc.addEventListener('click', e => moved && (e.preventDefault(), e.stopPropagation()), true);
    const id = sc.dataset.arrows;
    if (id) $$(`[data-for="${id}"]`).forEach(b => b.addEventListener('click', () =>
      sc.scrollBy({ left: (b.dataset.dir === 'next' ? 1 : -1) * Math.min(sc.clientWidth * .8, 420), behavior: 'smooth' })));
  });

  /* ---- Reviews auto-advance ---- */
  const rt = $('.rev-track');
  if (rt && !reduce) {
    let hover = false; rt.addEventListener('pointerenter', () => hover = true); rt.addEventListener('pointerleave', () => hover = false);
    setInterval(() => { if (hover || document.hidden) return;
      const end = rt.scrollLeft + rt.clientWidth >= rt.scrollWidth - 10;
      end ? rt.scrollTo({ left: 0, behavior: 'smooth' }) : rt.scrollBy({ left: 440, behavior: 'smooth' }); }, 6000);
  }

  /* ---- Gallery filter + lightbox ---- */
  const items = $$('.g-item');
  if (items.length) {
    $$('.fchip').forEach(c => c.addEventListener('click', () => {
      $$('.fchip').forEach(x => x.classList.toggle('on', x === c));
      const f = c.dataset.f;
      items.forEach(it => it.classList.toggle('hide', f !== 'all' && it.dataset.cat !== f));
      history.replaceState(null, '', f === 'all' ? location.pathname : '#' + f);
    }));
    const h = location.hash.slice(1); const hc = h && $(`.fchip[data-f="${h}"]`); hc && hc.click();
    const lb = $('.lb'), lbImg = $('.lb img'), lbCap = $('.lb figcaption'), lbCount = $('.lb .count');
    let cur = 0, list = [];
    const open = n => { list = items.filter(x => !x.classList.contains('hide')); cur = (n + list.length) % list.length;
      const it = list[cur]; lbImg.src = it.dataset.full; lbImg.alt = it.dataset.cap;
      lbCap.innerHTML = `<small>${it.dataset.label}</small>${it.dataset.cap}`; lbCount.textContent = `${cur + 1} / ${list.length}`; lb.classList.add('open'); lb.setAttribute('aria-hidden', 'false'); document.body.style.overflow = 'hidden'; };
    const close = () => { lb.classList.remove('open'); lb.setAttribute('aria-hidden', 'true'); document.body.style.overflow = ''; };
    items.forEach(it => it.addEventListener('click', () => { list = items.filter(x => !x.classList.contains('hide')); open(list.indexOf(it)); }));
    $('.lb .x').addEventListener('click', close); $('.lb .p').addEventListener('click', () => open(cur - 1)); $('.lb .n').addEventListener('click', () => open(cur + 1));
    lb.addEventListener('click', e => e.target === lb && close());
    addEventListener('keydown', e => { if (!lb.classList.contains('open')) return; e.key === 'Escape' && close(); e.key === 'ArrowLeft' && open(cur - 1); e.key === 'ArrowRight' && open(cur + 1); });
    let tx = 0; lb.addEventListener('touchstart', e => tx = e.touches[0].clientX, { passive: true });
    lb.addEventListener('touchend', e => { const d = e.changedTouches[0].clientX - tx; Math.abs(d) > 50 && open(cur + (d < 0 ? 1 : -1)); });
  }

  /* ---- Services page scrollspy ---- */
  const sn = $$('.svc-nav a');
  if (sn.length) {
    const so = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) sn.forEach(a => a.classList.toggle('on', a.hash === '#' + e.target.id)); }), { rootMargin: '-35% 0px -55% 0px' });
    $$('.svc').forEach(s => so.observe(s));
  }

  /* ---- Opening hours (America/New_York) ---- */
  const hrs = $('.hours');
  if (hrs) {
    const parts = new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', weekday: 'short', hour: 'numeric', hour12: false }).formatToParts(new Date());
    const wd = parts.find(p => p.type === 'weekday').value, hr = parseInt(parts.find(p => p.type === 'hour').value) % 24;
    const days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], isOpen = days.includes(wd) && hr >= 7 && hr < 18;
    $$('li', hrs).forEach(li => li.classList.toggle('today', li.dataset.d === wd));
    const on = $('.open-now', hrs); on.textContent = isOpen ? 'Open now' : 'Closed now'; on.classList.toggle('yes', isOpen);
  }

  /* ---- Estimate form (Home + Contact): same form, opens the email app ---- */
  const qp = new URLSearchParams(location.search);
  $$('form.quick').forEach(f => {
    const prefill = (n, v) => { const el = f.elements[n]; if (el && v) el.value = v; };
    prefill('name', qp.get('name')); prefill('phone', qp.get('phone')); prefill('service', qp.get('service'));
    const bad = (el, cond) => { el.closest('.field').classList.toggle('bad', cond); return !cond; };
    f.addEventListener('submit', e => {
      e.preventDefault();
      const a = bad(f.elements.name, !f.elements.name.value.trim());
      const b = bad(f.elements.phone, f.elements.phone.value.replace(/\D/g, '').length < 7);
      if (!(a && b)) return;
      const v = n => f.elements[n].value.trim();
      const body = 'Service: ' + v('service') + '\nName: ' + v('name') + '\nPhone: ' + v('phone');
      const href = 'mailto:' + (f.querySelector('.note a, .quick-done a')?.textContent || '') + '?subject=' + encodeURIComponent('Free estimate request — ' + v('service')) + '&body=' + encodeURIComponent(body);
      f.classList.add('sent');
      setTimeout(() => (location.href = href), 500);
    });
  });

  onScroll();
})();
