/* BlackCodeLabs first-visit pop-up: industry -> need -> details -> matching article.
 *
 * Light by design: no libraries, CSS fetched only when the pop-up opens, and it
 * waits for a real visitor so crawlers never see it. It opens by itself once per
 * visit (a browser session, tracked with a session cookie that disappears when
 * the browser closes). After that, the "Quote" buttons open it on demand.
 * Add ?bclpopup=1 to any URL to force it (testing).
 */
(function () {
  'use strict';
  var script = document.currentScript;
  var dataEl = document.getElementById('bcl-funnel-data');
  if (!script || !dataEl) return;

  var CFG = JSON.parse(dataEl.textContent);
  var CSS = script.getAttribute('data-css');
  var ENDPOINT = script.getAttribute('data-endpoint');
  var GO = script.getAttribute('data-go') || '/industries/';
  var KEY = 'bcl_funnel';

  var store = {
    get: function () { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } },
    set: function (v) { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) { /* private mode */ } }
  };
  var state = store.get();
  var niches = {}; CFG.niches.forEach(function (n) { niches[n.slug] = n; });

  var cssPromise = null;
  function loadCss() {
    if (cssPromise) return cssPromise;
    cssPromise = new Promise(function (resolve) {
      var l = document.createElement('link');
      l.rel = 'stylesheet'; l.href = CSS;
      l.onload = l.onerror = function () { resolve(); };
      document.head.appendChild(l);
    });
    return cssPromise;
  }

  // ---- returning visitor: a small "for your industry" strip where the page asks for it
  var slot = document.querySelector('[data-bcl-foryou]');
  if (slot && state.niche && niches[state.niche]) {
    loadCss().then(function () {
      var n = niches[state.niche];
      slot.className = 'bcl-foryou';
      slot.appendChild(document.createTextNode('Picked ' + n.name + '? '));
      var a = document.createElement('a');
      a.href = GO + n.slug + '/'; a.textContent = 'See everything we build for ' + n.name + ' →';
      slot.appendChild(a);
      slot.hidden = false;
    });
  }

  // ---- should the pop-up open by itself?
  // Once per visit: a session cookie (no expiry) marks it as seen until the browser is closed.
  // data-funnel="always" (home page) opens it after a 12 s delay; "off" pages never open it by themselves.
  var SEEN = 'bcl_funnel_seen';
  var seen = document.cookie.split('; ').indexOf(SEEN + '=1') !== -1;
  function markSeen() { document.cookie = SEEN + '=1; path=/; SameSite=Lax' + (location.protocol === 'https:' ? '; Secure' : ''); }
  var force = /[?&]bclpopup=1\b/.test(location.search);
  var mode = document.body.getAttribute('data-funnel');
  var always = mode === 'always';
  var auto = force || !(seen || mode === 'off' || navigator.webdriver ||
                        /bot|crawl|spider|slurp|lighthouse|preview|headless/i.test(navigator.userAgent));

  var shown = false, t0 = Date.now();
  var EVENTS = ['scroll', 'pointerdown', 'keydown', 'mousemove', 'touchstart'];
  function arm() {
    EVENTS.forEach(function (e) { window.removeEventListener(e, arm, { passive: true }); });
    setTimeout(autoOpen, Math.max(0, 15000 - (Date.now() - t0)));
  }
  // The home page splash screen plays first; the pop-up opens once it has lifted away.
  function afterSplash(fn) {
    var tries = 0;
    (function wait() { if (!document.getElementById('loader') || ++tries > 60) setTimeout(fn, tries > 1 ? 500 : 0); else setTimeout(wait, 150); })();
  }
  function autoOpen() { afterSplash(function () { if (!shown && !root && !pending) { markSeen(); open(); } }); }
  if (auto) {
    if (force || always) setTimeout(autoOpen, force ? 300 : 12000);
    else EVENTS.forEach(function (e) { window.addEventListener(e, arm, { passive: true }); });
  }

  // ---- "Quote" buttons open the same pop-up on demand, on every page.
  // Capture phase, so the page-transition link handler in shared.js never sees the click.
  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-bcl-quote]');
    if (!t || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    e.stopPropagation();
    var drawer = document.querySelector('.mobile-drawer.open');
    if (drawer) {
      drawer.classList.remove('open');
      var burger = document.querySelector('.hamburger');
      if (burger) burger.classList.remove('open');
      document.body.style.overflow = '';
    }
    open();
  }, true);

  // ---- icons: Feather (MIT) paths sent in the config by Home/niches.py
  var ICONS = CFG.icons || {};
  function icon(name) {
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (ICONS[name] || '') + '</svg>';
  }
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }

  var root, dialog, body, lastFocus, step3At = 0, pending = false;
  // serviceChosen separates "not sure yet" (service '') from "not answered yet"
  var choice = { niche: '', service: '', serviceChosen: false, form: {} };
  if (state.niche && niches[state.niche]) choice.niche = state.niche;
  if (state.done && typeof state.service === 'string') { choice.service = state.service; choice.serviceChosen = true; }

  var startAt = 1;
  function open() {
    if (pending || root) return;  // already opening or on screen
    pending = true;
    shown = true;
    var preset = document.body.getAttribute('data-niche');
    if (preset && niches[preset]) choice.niche = preset;
    startAt = preset && niches[preset] ? 2 : 1;
    loadCss().then(function () { pending = false; build(); });
  }

  function build() {
    lastFocus = document.activeElement;
    root = el('div', 'bclf');
    root.addEventListener('mousedown', function (e) { if (e.target === root) dismiss(); });
    dialog = el('div', 'bclf-dialog');
    dialog.setAttribute('role', 'dialog');
    dialog.setAttribute('aria-modal', 'true');
    dialog.setAttribute('aria-labelledby', 'bclf-title');
    var close = el('button', 'bclf-close', '×');
    close.type = 'button'; close.setAttribute('aria-label', 'Close');
    close.addEventListener('click', dismiss);
    body = el('div');
    dialog.appendChild(close); dialog.appendChild(body); root.appendChild(dialog);
    document.body.appendChild(root);
    document.documentElement.style.overflow = 'hidden';
    document.addEventListener('keydown', onKey);
    opening = true;
    if (startAt === 2) stepService(); else stepNiche();
    opening = false;
    dialog.tabIndex = -1;
    dialog.focus({ preventScroll: true });  // no focus ring on a card until the visitor uses the keyboard
    requestAnimationFrame(function () { root.classList.add('is-open'); });
  }

  function header(n, eyebrow, title, sub) {
    body.innerHTML = '';
    var top = el('div', 'bclf-top');
    var steps = el('div', 'bclf-steps');
    for (var i = 1; i <= 3; i++) { var s = el('i'); if (i <= n) s.className = 'on'; steps.appendChild(s); }
    top.appendChild(steps);
    top.appendChild(el('span', 'bclf-eyebrow', eyebrow));
    body.appendChild(top);
    var h = el('h2'); h.id = 'bclf-title'; h.textContent = title; body.appendChild(h);
    if (sub) body.appendChild(el('p', 'bclf-sub', sub));
  }

  function card(iconName, title, sub, onClick, extraCls, selected) {
    var b = el('button', 'bclf-card' + (extraCls ? ' ' + extraCls : '') + (selected ? ' is-selected' : ''));
    b.type = 'button';
    b.setAttribute('aria-pressed', selected ? 'true' : 'false');
    if (iconName) { var ic = el('span', 'bclf-ic'); ic.innerHTML = icon(iconName); b.appendChild(ic); }
    var t = el('span'); t.appendChild(el('b', null, title)); if (sub) t.appendChild(el('span', null, sub));
    b.appendChild(t);
    b.addEventListener('click', onClick);
    return b;
  }

  function nav(n) {
    var bar = el('div', 'bclf-nav');
    var back = el('button', 'bclf-navbtn', '← Back'); back.type = 'button';
    if (n === 1) back.disabled = true;
    else back.addEventListener('click', n === 2 ? stepNiche : stepService);
    bar.appendChild(back);
    if (n < 3) {
      var next = el('button', 'bclf-navbtn bclf-next', 'Next →'); next.type = 'button';
      next.disabled = n === 1 ? !choice.niche : !choice.serviceChosen;
      next.addEventListener('click', n === 1 ? stepService : stepDetails);
      bar.appendChild(next);
    }
    return bar;
  }

  function stepNiche() {
    header(1, 'Step 1 of 3', 'What industry are you in?',
      'We build AI-powered systems for businesses like yours. Pick yours and we will show you what we can do.');
    var listed = CFG.niches.filter(function (n) { return n.slug !== 'other'; }).length;
    var g = el('div', 'bclf-grid ' + (listed % 4 === 0 ? 'bclf-four' : 'bclf-three'));
    var other = null;
    CFG.niches.forEach(function (n) {
      if (n.slug === 'other') { other = n; return; }
      g.appendChild(card(n.icon, n.name, n.label, function () { choice.niche = n.slug; stepService(); }, null,
        n.slug === choice.niche));
    });
    body.appendChild(g);
    if (other) {
      var o = el('div', 'bclf-other');
      o.appendChild(card(other.icon, 'My industry is not listed', 'We build for any business. Tell us about yours.',
        function () { choice.niche = other.slug; stepService(); }, 'bclf-wide', choice.niche === other.slug));
      body.appendChild(o);
    }
    body.appendChild(nav(1));
    focusFirst();
  }

  function stepService() {
    var n = niches[choice.niche];
    header(2, 'Step 2 of 3', 'What would help your ' + n.noun + ' most?', null);
    body.appendChild(el('span', 'bclf-chip', n.slug === 'other' ? 'Other business' : n.name));
    var g = el('div', 'bclf-grid bclf-four bclf-svc');
    CFG.services.forEach(function (s) {
      g.appendChild(card(s.icon, s.name, s.short, function () { pickService(s.slug); }, null,
        choice.serviceChosen && choice.service === s.slug));
    });
    g.appendChild(card(null, 'Not sure yet, show me everything', null, function () { pickService(''); }, 'bclf-ghost',
      choice.serviceChosen && choice.service === ''));
    body.appendChild(g);
    body.appendChild(nav(2));
    focusFirst();
  }

  function pickService(slug) { choice.service = slug; choice.serviceChosen = true; stepDetails(); }

  function field(label, name, opts) {
    opts = opts || {};
    var f = el('div', 'bclf-field' + (opts.full ? ' full' : ''));
    var id = 'bclf-' + name;
    var l = el('label'); l.htmlFor = id; l.textContent = label;
    if (opts.required) { l.appendChild(document.createTextNode(' ')); l.appendChild(el('b', null, '*')); }
    var input = el(opts.textarea ? 'textarea' : 'input');
    input.id = id; input.name = name;
    if (!opts.textarea) input.type = opts.type || 'text';
    if (opts.autocomplete) input.autocomplete = opts.autocomplete;
    if (opts.placeholder) input.placeholder = opts.placeholder;
    if (opts.max) input.maxLength = opts.max;
    var err = el('span', 'bclf-err');
    f.appendChild(l); f.appendChild(input); f.appendChild(err);
    return { wrap: f, input: input, err: err };
  }

  function stepDetails() {
    var n = niches[choice.niche];
    step3At = Date.now();
    header(3, 'Step 3 of 3', 'Almost there. Who are we talking to?',
      'We will take you straight to the solution for your ' + n.noun + '.');
    var form = el('form', 'bclf-form');
    form.noValidate = true;
    var fName = field('Your name', 'name', { required: true, autocomplete: 'name', max: 120 });
    var fCo = field('Company (optional)', 'company', { autocomplete: 'organization', max: 160 });
    var fGoal = field('What do you want to build? (optional)', 'goal', { textarea: true, full: true, max: 1500,
      placeholder: 'e.g. a system that follows up every lead and tracks my agents' });
    var fPhone = field('WhatsApp or phone (optional)', 'phone', { type: 'tel', autocomplete: 'tel', max: 40, placeholder: '0712 345 678' });
    var hp = el('input', 'bclf-hp'); hp.name = 'website'; hp.tabIndex = -1; hp.autocomplete = 'off'; hp.setAttribute('aria-hidden', 'true');
    fPhone.wrap.className += ' full';
    [fName, fCo, fPhone, fGoal].forEach(function (f) {
      f.input.value = choice.form[f.input.name] || '';
      f.input.addEventListener('input', function () { choice.form[f.input.name] = f.input.value; });
    });
    [fName, fCo, fPhone, fGoal].forEach(function (f) { form.appendChild(f.wrap); });
    form.appendChild(hp);

    var actions = el('div', 'bclf-actions');
    var submit = el('button', 'bclf-btn', 'Show my solution →'); submit.type = 'submit';
    var skip = el('button', 'bclf-link', 'Skip and just show me'); skip.type = 'button';
    skip.addEventListener('click', function () { finish(goUrl()); });
    actions.appendChild(submit); actions.appendChild(skip);
    form.appendChild(actions);
    form.appendChild(el('p', 'bclf-note', 'We only use this to help with your project. No spam.'));
    body.appendChild(form);
    body.appendChild(nav(3));

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      [fName, fPhone].forEach(function (f) { f.err.textContent = ''; f.input.classList.remove('bad'); });
      if (fName.input.value.trim().length < 2) {
        bad(fName, 'Please tell us your name'); return;
      }
      submit.disabled = true; submit.textContent = 'Taking you there…';
      var payload = {
        niche: choice.niche, service: choice.service, name: fName.input.value, company: fCo.input.value,
        goal: fGoal.input.value, phone: fPhone.input.value, website: hp.value,
        elapsed: Date.now() - step3At, page: location.pathname
      };
      fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload), credentials: 'same-origin' })
        .then(function (r) { return r.json().then(function (d) { return { status: r.status, data: d }; }); })
        .then(function (res) {
          if (res.status === 422 && res.data.errors) {
            if (res.data.errors.name) bad(fName, res.data.errors.name);
            if (res.data.errors.phone) bad(fPhone, res.data.errors.phone);
            submit.disabled = false; submit.textContent = 'Show my solution →';
            return;
          }
          finish(res.data.redirect || goUrl());
        })
        .catch(function () { finish(goUrl()); });
    });
    fName.input.focus();
  }

  function bad(f, msg) { f.err.textContent = msg; f.input.classList.add('bad'); f.input.focus(); }
  function goUrl() { return GO + choice.niche + '/go/' + (choice.service || 'all') + '/'; }

  function finish(url) {
    store.set({ done: Date.now(), niche: choice.niche, service: choice.service });
    location.href = url;
  }

  function dismiss() {
    store.set({ dismissed: Date.now(), done: state.done, niche: choice.niche || state.niche || '',
                service: choice.serviceChosen ? choice.service : state.service });
    var r = root; root = null;
    r.classList.remove('is-open');
    document.documentElement.style.overflow = '';
    document.removeEventListener('keydown', onKey);
    setTimeout(function () { if (r.parentNode) r.parentNode.removeChild(r); }, 260);
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  var opening = false;
  function focusFirst() {
    if (opening) return;
    var f = dialog.querySelector('.bclf-card.is-selected') || dialog.querySelector('.bclf-card, input, button.bclf-btn');
    if (f) f.focus({ preventScroll: true });
  }

  function onKey(e) {
    if (e.key === 'Escape') { dismiss(); return; }
    if (e.key !== 'Tab') return;
    var items = dialog.querySelectorAll('button, input:not(.bclf-hp), textarea, a[href]');
    if (!items.length) return;
    var first = items[0], last = items[items.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }
})();
