/* =========================================================
   Site UI: header, menu, reveal, lightbox, accordion,
   apartment filters, live price labels, toast, share.
   ========================================================= */
(function (I) {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var cfg = I.config;
  document.documentElement.classList.remove('no-js');

  I.toast = function (msg) {
    var t = $('#toast'); if (!t) return;
    t.textContent = msg; t.classList.add('is-visible');
    clearTimeout(I.toast._t); I.toast._t = setTimeout(function () { t.classList.remove('is-visible'); }, 3200);
  };

  document.addEventListener('DOMContentLoaded', function () {
    var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

    /* stagger: items in grids reveal one after another */
    $$('.grid,.people,.review-wall,.amenities,.rates,.rules,.key-facts,.guide-grid,.discount-band,.list-check,.f-grid').forEach(function (g) {
      var i = 0;
      Array.prototype.forEach.call(g.children, function (c) {
        if (c.hidden || c.tagName === 'INPUT') return;
        c.classList.add('reveal'); c.style.setProperty('--d', (Math.min(i++, 8) * 0.08) + 's');
      });
    });

    /* reading progress + gentle hero parallax */
    var bar = document.createElement('div'); bar.className = 'scroll-progress'; bar.setAttribute('aria-hidden', 'true'); document.body.appendChild(bar);
    var heroPic = $('.hero picture'), ticking = false;
    function frame() {
      var max = document.documentElement.scrollHeight - innerHeight;
      bar.style.transform = 'scaleX(' + (max > 0 ? Math.min(1, scrollY / max) : 0) + ')';
      if (heroPic && !reduce && scrollY < innerHeight * 1.2) heroPic.style.transform = 'translate3d(0,' + (scrollY * 0.22).toFixed(1) + 'px,0)';
      ticking = false;
    }
    addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, { passive: true });
    frame();

    /* header + back to top */
    var header = $('.site-header'), top = $('.back-top');
    var onScroll = function () { if (header) header.classList.toggle('is-scrolled', scrollY > 8); if (top) top.classList.toggle('is-visible', scrollY > 800); };
    addEventListener('scroll', onScroll, { passive: true }); onScroll();
    if (top) top.addEventListener('click', function () { scrollTo({ top: 0, behavior: 'smooth' }); });

    /* mobile drawer */
    var drawer = $('#drawer'), burger = $('#burger');
    var setDrawer = function (open) {
      if (!drawer) return;
      drawer.classList.toggle('is-open', open); drawer.setAttribute('aria-hidden', String(!open)); burger.setAttribute('aria-expanded', String(open));
      document.body.style.overflow = open ? 'hidden' : '';
      if (open) { var f = $('a,button', drawer); if (f) f.focus(); } else burger.focus();
    };
    if (burger) burger.addEventListener('click', function () { setDrawer(true); });
    if (drawer) drawer.addEventListener('click', function (e) { if (e.target === drawer || e.target.closest('[data-close-drawer]')) setDrawer(false); });

    /* desktop submenu: keyboard + touch */
    $$('.has-sub > button').forEach(function (b) {
      b.addEventListener('click', function () { var li = b.parentElement, o = !li.classList.contains('is-open'); $$('.has-sub').forEach(function (x) { x.classList.remove('is-open'); x.firstElementChild.setAttribute('aria-expanded', 'false'); }); li.classList.toggle('is-open', o); b.setAttribute('aria-expanded', String(o)); });
    });
    document.addEventListener('click', function (e) { if (!e.target.closest('.has-sub')) $$('.has-sub').forEach(function (x) { x.classList.remove('is-open'); x.firstElementChild.setAttribute('aria-expanded', 'false'); }); });
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      if (drawer && drawer.classList.contains('is-open')) setDrawer(false);
      $$('.has-sub').forEach(function (x) { x.classList.remove('is-open'); });
      closeLB(); closeModals();
    });

    /* reveal on scroll */
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } }); }, { rootMargin: '0px 0px -40px 0px', threshold: .1 });
      $$('.reveal').forEach(function (el) { io.observe(el); });
    } else $$('.reveal').forEach(function (el) { el.classList.add('is-in'); });

    /* accordion */
    document.addEventListener('click', function (e) {
      var b = e.target.closest('.acc-item > button'); if (!b) return;
      var it = b.parentElement, open = !it.classList.contains('is-open');
      it.classList.toggle('is-open', open); b.setAttribute('aria-expanded', String(open));
    });

    /* lightbox */
    var lb = $('#lightbox'), items = [], idx = 0, lastFocus = null;
    function show(i) {
      idx = (i + items.length) % items.length; var it = items[idx];
      $('img', lb).src = it.src; $('img', lb).alt = it.alt; $('figcaption', lb).textContent = it.alt + ' (' + (idx + 1) + ' of ' + items.length + ')';
    }
    function closeLB() { if (lb && lb.classList.contains('is-open')) { lb.classList.remove('is-open'); document.body.style.overflow = ''; if (lastFocus) lastFocus.focus(); } }
    document.addEventListener('click', function (e) {
      var t = e.target.closest('[data-lightbox]');
      if (t && lb) {
        var g = t.dataset.lightbox; var all = $$('[data-lightbox="' + g + '"]');
        items = all.map(function (x) { return { src: x.dataset.full, alt: x.dataset.alt }; });
        lastFocus = t; lb.classList.add('is-open'); document.body.style.overflow = 'hidden'; show(all.indexOf(t)); $('.lb-close', lb).focus(); return;
      }
      if (!lb || !lb.classList.contains('is-open')) return;
      if (e.target.closest('.lb-close') || e.target === lb) closeLB();
      else if (e.target.closest('.lb-prev')) show(idx - 1);
      else if (e.target.closest('.lb-next')) show(idx + 1);
    });
    document.addEventListener('keydown', function (e) { if (lb && lb.classList.contains('is-open')) { if (e.key === 'ArrowLeft') show(idx - 1); if (e.key === 'ArrowRight') show(idx + 1); } });

    /* modals */
    function closeModals() { $$('.modal.is-open').forEach(function (m) { m.classList.remove('is-open'); }); document.body.style.overflow = ''; }
    document.addEventListener('click', function (e) {
      var o = e.target.closest('[data-modal]'); if (o) { var m = $('#' + o.dataset.modal); if (m) { m.classList.add('is-open'); document.body.style.overflow = 'hidden'; var f = $('input,button', m); if (f) f.focus(); } }
      if (e.target.closest('.modal-close') || e.target.classList.contains('modal')) closeModals();
    });

    /* live price labels: <span data-price="apt-id" data-kind="nightly|weekly|monthly"> */
    function renderPrices() {
      var cur = I.currency ? I.currency() : 'KES', k = cur === 'USD' ? 'usd' : 'kes';
      $$('[data-price]').forEach(function (el) {
        var a = cfg.apartments[el.dataset.price]; if (!a || !a.nightly) return;
        var base = a.nightly[k] != null ? a.nightly[k] : a.nightly.kes / cfg.fxKesPerUsd, kind = el.dataset.kind || 'nightly', v = base;
        if (kind === 'weekly') v = base * 7 * (1 - cfg.discounts.weekly.percent / 100);
        if (kind === 'monthly') v = base * 30 * (1 - cfg.discounts.monthly.percent / 100);
        el.textContent = I.calc.money(v, cur);
      });
      $$('[data-cur-toggle] [data-cur]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.cur === cur)); });
    }
    document.addEventListener('click', function (e) { var b = e.target.closest('[data-cur-toggle] [data-cur]'); if (b) I.currency(b.dataset.cur); });
    document.addEventListener('indigo:currency', renderPrices);
    renderPrices();
    $$('[data-discount="weekly"]').forEach(function (el) { el.textContent = cfg.discounts.weekly.percent + '%'; });
    $$('[data-discount="monthly"]').forEach(function (el) { el.textContent = cfg.discounts.monthly.percent + '%'; });

    /* apartments filter */
    var list = $('#aptList');
    if (list) {
      var f = $('#aptFilters'), cards = $$('[data-apt-card]', list), out = $('#aptCount');
      var apply = function () {
        var area = f.elements.area.value, beds = +f.elements.beds.value || 0, guests = +f.elements.guests.value || 0, n = 0;
        cards.forEach(function (c) {
          var ok = (!area || c.dataset.area === area) && (!beds || +c.dataset.beds >= beds) && (!guests || !c.dataset.guests || +c.dataset.guests >= guests);
          c.hidden = !ok; if (ok) n++;
        });
        out.textContent = n + (n === 1 ? ' apartment' : ' apartments');
        $('#aptEmpty').hidden = n > 0;
      };
      f.addEventListener('change', apply); f.addEventListener('reset', function () { setTimeout(apply); }); apply();
    }

    /* copy link (guidebooks) */
    document.addEventListener('click', function (e) {
      var c = e.target.closest('[data-copy]'); if (!c) return;
      var url = c.dataset.copy || location.href;
      (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject()).then(function () { I.toast('Link copied'); }).catch(function () { I.toast(url); });
    });
    $$('[data-share]').forEach(function (b) { if (!navigator.share) b.hidden = true; b.addEventListener('click', function () { navigator.share({ title: document.title, url: b.dataset.share || location.href }).catch(function () {}); }); });

    /* mobile booking bar on apartment pages */
    if ($('.mobile-book')) document.body.classList.add('has-mobile-book');
  });
})(window.INDIGO = window.INDIGO || {});

/* ---------- home: residences showcase tabs (auto-rotating) ---------- */
(function () {
  'use strict';
  document.addEventListener('DOMContentLoaded', function () {
    var root = document.querySelector('[data-res]'); if (!root) return;
    var tabs = [].slice.call(root.querySelectorAll('[role="tab"]')), panels = [].slice.call(root.querySelectorAll('[role="tabpanel"]'));
    var MS = 2500, RESUME = 4000, timer = null, resumeT = null, cur = 0, hover = false, visible = true;
    root.style.setProperty('--res-ms', MS + 'ms');
    function show(i, focus) {
      cur = (i + tabs.length) % tabs.length;
      tabs.forEach(function (t, k) { var on = k === cur; t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1; });
      panels.forEach(function (p, k) { var on = k === cur; p.hidden = !on; p.classList.toggle('is-active', on); });
      if (focus) tabs[cur].focus();
      var strip = tabs[cur].parentElement;
      if (strip.scrollWidth > strip.clientWidth) strip.scrollTo({ left: tabs[cur].offsetLeft - 16, behavior: 'smooth' });
    }
    function stop() { clearInterval(timer); timer = null; root.classList.remove('is-auto'); }
    function start() {
      stop(); if (hover || !visible || document.hidden) return;
      // restart the timer bar on the active tab
      root.classList.remove('is-auto'); void root.offsetWidth; root.classList.add('is-auto');
      timer = setInterval(function () { show(cur + 1); root.classList.remove('is-auto'); void root.offsetWidth; root.classList.add('is-auto'); }, MS);
    }
    function pauseThenResume() { stop(); clearTimeout(resumeT); resumeT = setTimeout(start, RESUME); }

    tabs.forEach(function (t, i) { t.addEventListener('click', function () { show(i); pauseThenResume(); }); });
    root.addEventListener('keydown', function (e) {
      if (!e.target.matches('[role="tab"]')) return;
      var d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
      if (d) { e.preventDefault(); show(cur + d, true); pauseThenResume(); }
      if (e.key === 'Home') { e.preventDefault(); show(0, true); pauseThenResume(); }
      if (e.key === 'End') { e.preventDefault(); show(tabs.length - 1, true); pauseThenResume(); }
    });
    // thumbnails swap the big photo
    root.addEventListener('click', function (e) {
      var b = e.target.closest('[data-swap]'); if (!b) return;
      pauseThenResume();
      var panel = b.closest('.res-panel'), img = panel.querySelector('[data-res-main]'), src = panel.querySelector('source');
      [].forEach.call(panel.querySelectorAll('[data-swap]'), function (x) { x.classList.toggle('is-on', x === b); x.setAttribute('aria-pressed', x === b); });
      img.classList.add('is-swapping');
      setTimeout(function () { if (src) src.srcset = b.dataset.swap; img.src = b.dataset.swap; img.alt = b.dataset.alt; img.onload = function () { img.classList.remove('is-swapping'); }; }, 220);
    });
    // pause only while the pointer is over it; resume when it leaves
    root.addEventListener('mouseenter', function () { hover = true; stop(); });
    root.addEventListener('mouseleave', function () { hover = false; clearTimeout(resumeT); resumeT = setTimeout(start, 600); });
    document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { es.forEach(function (en) { visible = en.isIntersecting; visible ? start() : stop(); }); }, { threshold: .25 }).observe(root);
    } else start();
  });
})();
