/* =========================================================
   Booking wizard (Book Online page) and the quick quote panel
   on each tour/transfer page. Prices come from config.js.
   ========================================================= */
(function (T) {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var C = T.calc, cfg = T.config;
  var ROOT = document.documentElement.getAttribute('data-root') || '';
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };

  function fmtDate(s) { var d = C.parse(s); return d ? d.toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' }) : ''; }
  function price(q, cur) { return C.money(cur === 'ISK' ? q.isk : q.eur, cur); }

  /* ---------------- quick quote panel (tour / transfer pages) ---------------- */
  function initQuick(box) {
    var sid = box.dataset.quickBook, s = cfg.services[sid]; if (!s) return;
    var routeSel = $('[name="route"]', box), dateIn = $('[name="date"]', box), pax = 2, out = $('[data-q-out]', box);
    if (dateIn) dateIn.min = C.todayISO();
    function render() {
      var cur = T.currency(), q = C.quote({ service: sid, route: routeSel ? routeSel.value : s.routes[0].id, pax: pax }, cfg);
      $('[data-pax-out]', box).textContent = pax + (pax === 1 ? ' passenger' : ' passengers');
      $$('[data-cur]', box).forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.cur === cur)); });
      if (q.onRequest) out.innerHTML = '<span class="qp-label">Price</span><b class="qp-price">On request</b><small>' + esc(q.reason) + '</small>';
      else out.innerHTML = '<span class="qp-label">Your price · ' + esc(q.bandLabel) + '</span><b class="qp-price bump">' + price(q, cur) + '</b><small>per vehicle, not per person · ' + esc(q.duration) + '</small>';
      var p = new URLSearchParams({ service: sid, route: q.routeId, pax: pax });
      if (dateIn && dateIn.value) p.set('date', dateIn.value);
      $('[data-q-continue]', box).href = ROOT + 'book-online/index.html?' + p.toString() + '#wizard';
      var msg = 'Hello Ruth, I’d like to book: ' + s.name + ' (' + q.route + '), ' + pax + ' passenger' + (pax === 1 ? '' : 's') + (dateIn && dateIn.value ? ', ' + fmtDate(dateIn.value) : '') + (q.onRequest ? '.' : ', quoted ' + C.money(q.eur, 'EUR') + '.');
      $('[data-q-wa]', box).href = 'https://wa.me/' + cfg.contact.whatsapp + '?text=' + encodeURIComponent(msg);
    }
    box.addEventListener('click', function (e) {
      var g = e.target.closest('[data-pax]'); if (g) { pax = Math.max(1, Math.min(16, pax + (+g.dataset.pax))); render(); }
      var c = e.target.closest('[data-cur]'); if (c) T.currency(c.dataset.cur);
    });
    if (routeSel) routeSel.addEventListener('change', render);
    if (dateIn) dateIn.addEventListener('change', render);
    document.addEventListener('tsi:currency', render);
    render();
  }

  /* ---------------- booking wizard ---------------- */
  function initWizard(form) {
    var steps = $$('.wz-step', form), bars = $$('.wz-progress li'), cur = 0, pax = 2;
    var svcInputs = $$('input[name="service"]', form), routeBox = $('[data-routes]', form), sum = $('[data-summary]');
    var timeSel = $('[name="time"]', form), dateIn = $('[name="date"]', form);
    dateIn.min = C.todayISO();
    // time options every 15 minutes
    var opts = '<option value="">Select time…</option>';
    for (var h = 0; h < 24; h++) for (var m = 0; m < 60; m += 15) { var t = String(h).padStart(2, '0') + ':' + String(m).padStart(2, '0'); opts += '<option>' + t + '</option>'; }
    timeSel.innerHTML = opts;

    function service() { var c = svcInputs.filter(function (i) { return i.checked; })[0]; return c ? c.value : ''; }
    function route() { var r = $('input[name="route"]:checked', form); return r ? r.value : ''; }

    function renderRoutes() {
      var s = cfg.services[service()]; if (!s) { routeBox.innerHTML = ''; return; }
      var c = T.currency(), keep = route();
      routeBox.innerHTML = '<span class="label" id="rt-l">Route or option</span><div class="route-list" role="radiogroup" aria-labelledby="rt-l">' + s.routes.map(function (r, i) {
        var p = r.price ? C.money(c === 'ISK' ? C.toIsk(r.price.small, cfg) : r.price.small, c) + ' / ' + C.money(c === 'ISK' ? C.toIsk(r.price.large, cfg) : r.price.large, c) : 'Price on request';
        var checked = keep ? keep === r.id : i === 0;
        return '<label class="route"><input type="radio" name="route" value="' + r.id + '"' + (checked ? ' checked' : '') + '/><span><b>' + esc(r.label) + '</b><small>' + esc(r.duration) + ' · ' + p + '</small></span></label>';
      }).join('') + '</div><p class="route-note">Prices are per vehicle: 1–4 / 5–7 passengers.</p>';
      $$('[data-flight]', form).forEach(function (el) { el.hidden = !s.needsFlight; });
      if ($$('input[name="route"]', form).every(function (i) { return !i.checked; })) { var f = $('input[name="route"]', form); if (f) f.checked = true; }
    }

    function values() {
      return { service: service(), route: route(), pax: pax, date: dateIn.value, time: timeSel.value,
               flight: (form.elements.flight || {}).value || '', direction: (form.querySelector('input[name="direction"]:checked') || {}).value || '' };
    }

    function renderSummary() {
      var v = values(), s = cfg.services[v.service], c = T.currency();
      $('[data-pax-out]', form).textContent = pax + (pax === 1 ? ' passenger' : ' passengers');
      $('[data-band-note]', form).textContent = pax > cfg.maxPassengers ? 'Groups of more than ' + cfg.maxPassengers + ' need a larger vehicle. We’ll quote this for you.' : (pax > cfg.bands.small.max ? 'Priced for 5–7 passengers.' : 'Priced for 1–4 passengers.');
      $$('[data-cur]', sum).forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.cur === c)); });
      if (!s) { $('[data-sum-body]', sum).innerHTML = '<p class="muted">Choose a tour or transfer to see your price.</p>'; return null; }
      var q = C.quote({ service: v.service, route: v.route, pax: v.pax }, cfg);
      var full = C.quote({ service: v.service, route: v.route, pax: v.pax, date: v.date || undefined, time: v.time || undefined }, cfg);
      var inc = cfg.includes[s.kind] || [];
      var h = '<dl class="sum-list"><dt>Trip</dt><dd>' + esc(s.name) + '</dd><dt>Option</dt><dd>' + esc(q.route) + '</dd>' +
        '<dt>When</dt><dd>' + (v.date ? fmtDate(v.date) : '—') + (v.time ? ', ' + v.time : '') + '</dd><dt>Passengers</dt><dd>' + pax + '</dd>' +
        (s.needsFlight && v.flight ? '<dt>Flight</dt><dd>' + esc(v.flight.toUpperCase()) + '</dd>' : '') + '</dl>';
      h += q.onRequest ? '<div class="sum-total"><span>Price</span><b>On request</b></div><p class="sum-note">' + esc(q.reason) + ' We’ll reply with a quote.</p>'
                       : '<div class="sum-total"><span>Total · per vehicle</span><b class="bump">' + price(q, c) + '</b></div>' + (c === 'ISK' ? '<p class="sum-note">Shown in króna for guidance. Bookings are confirmed in euro (' + C.money(q.eur, 'EUR') + ').</p>' : '');
      h += '<h3>Included</h3><ul class="sum-inc">' + inc.map(function (i) { return '<li>' + esc(i) + '</li>'; }).join('') + '</ul><p class="sum-note">' + esc(cfg.notIncluded) + '</p>';
      if (v.service === 'blue-lagoon' && q.routeId === 'return') h += '<p class="sum-note"><b>Waiting time:</b> your driver waits up to 3–4 hours while you bathe.</p>';
      h += '<p class="sum-note"><b>Cancellation:</b> ' + esc(q.cancellation) + (full.ok && full.freeCancelUntil ? ' For this booking: free until ' + esc(full.freeCancelUntil) + ' (Iceland time).' : '') + '</p>';
      $('[data-sum-body]', sum).innerHTML = h;
      var mp = $('[data-mobile-total]'); if (mp) mp.textContent = q.onRequest ? 'On request' : price(q, c);
      return q;
    }

    function show(i, quiet) {
      cur = Math.max(0, Math.min(steps.length - 1, i));
      steps.forEach(function (s, k) { s.hidden = k !== cur; });
      bars.forEach(function (b, k) { b.classList.toggle('is-done', k < cur); b.classList.toggle('is-current', k === cur); if (k === cur) b.setAttribute('aria-current', 'step'); else b.removeAttribute('aria-current'); });
      var h = steps[cur].querySelector('h2'); if (h && !quiet) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
      if (quiet) return;
      var top = form.getBoundingClientRect().top + scrollY - 90; if (scrollY > top) scrollTo({ top: top, behavior: 'smooth' });
    }

    function check(i) {
      var v = values(), errs = [], step = steps[i];
      $$('.has-error', step).forEach(function (f) { f.classList.remove('has-error'); });
      function bad(name, msg) { var el = form.elements[name]; var f = el && (el.closest ? el.closest('.field') : el[0].closest('.field')); if (f) f.classList.add('has-error'); errs.push(msg); }
      if (i === 0 && !v.service) errs.push('Choose a tour or transfer.');
      if (i === 1) {
        if (!C.parse(v.date)) bad('date', 'Choose a date.'); else if (v.date < C.todayISO()) bad('date', 'That date is in the past.');
        if (!C.validTime(v.time)) bad('time', 'Choose a pick-up time.');
        var s = cfg.services[v.service];
        if (s && s.needsFlight && v.flight && !C.validFlight(v.flight)) bad('flight', 'Check the flight number (for example FI614).');
      }
      if (i === 2 && !(form.elements.pickup.value || '').trim()) bad('pickup', 'Tell us where to pick you up.');
      if (i === 3) {
        ['name', 'email', 'phone'].forEach(function (n) {
          var el = form.elements[n], val = (el.value || '').trim();
          if (!val || (n === 'email' && !/^\S+@\S+\.\S+$/.test(val)) || (n === 'phone' && val.replace(/\D/g, '').length < 7)) bad(n, 'Check your ' + n + '.');
        });
        if (!form.elements.consent.checked) bad('consent', 'Please accept so we can reply.');
      }
      if (errs.length) { T.toast && T.toast(errs[0]); var f = step.querySelector('.has-error input,.has-error select,.has-error textarea'); if (f) f.focus(); }
      return !errs.length;
    }

    form.addEventListener('click', function (e) {
      if (e.target.closest('[data-next]')) { if (check(cur)) show(cur + 1); }
      if (e.target.closest('[data-prev]')) show(cur - 1);
      var g = e.target.closest('[data-pax]'); if (g) { pax = Math.max(1, Math.min(16, pax + (+g.dataset.pax))); renderSummary(); }
      var j = e.target.closest('[data-goto]'); if (j) show(+j.dataset.goto);
    });
    sum.addEventListener('click', function (e) { var c = e.target.closest('[data-cur]'); if (c) T.currency(c.dataset.cur); });
    form.addEventListener('change', function (e) { if (e.target.name === 'service') renderRoutes(); renderSummary(); });
    form.addEventListener('input', function (e) { var f = e.target.closest('.field'); if (f) f.classList.remove('has-error'); if (e.target.name === 'flight') renderSummary(); });
    document.addEventListener('tsi:currency', function () { renderRoutes(); renderSummary(); });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.elements.website.value) return;                                     // honeypot
      for (var i = 0; i < steps.length; i++) if (!check(i)) { show(i); return; }
      var v = values(), s = cfg.services[v.service], q = C.quote({ service: v.service, route: v.route, pax: v.pax, date: v.date, time: v.time }, cfg), el = form.elements;
      var data = {
        Service: s.name, Option: q.route, Date: fmtDate(v.date), 'Pick-up time': v.time, Passengers: v.pax,
        Flight: s.needsFlight ? (v.flight ? v.flight.toUpperCase() + (v.direction ? ' (' + v.direction + ')' : '') : '') : '',
        'Pick-up': el.pickup.value.trim(), 'Drop-off': el.dropoff.value.trim(),
        'Child seats': el.children.value !== '0' ? el.children.value + (el.childages.value.trim() ? ' (ages ' + el.childages.value.trim() + ')' : '') : '',
        'Extra stops / requests': el.extras.value.trim(),
        Price: q.onRequest ? 'On request' : C.money(q.eur, 'EUR') + ' per vehicle',
        Name: el.name.value.trim(), Email: el.email.value.trim(), 'Phone / WhatsApp': el.phone.value.trim(),
        'Reply by': (form.querySelector('input[name="channel"]:checked') || {}).value || 'WhatsApp', website: ''
      };
      var res = T.api.submitForm('booking', data);
      window.open(res.whatsappUrl, '_blank', 'noopener');
      var link = cfg.paymentLinks[v.service], box = $('[data-wizard-success]');
      box.innerHTML = '<div class="tick"><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg></div><h2 tabindex="-1">Your request is ready to send</h2>' +
        '<p class="muted">WhatsApp has opened with your booking request' + (q.onRequest ? '' : ' (' + C.money(q.eur, 'EUR') + ')') + '. Tap send and Ruth or Kristófer will confirm availability.</p>' +
        '<ol class="steps-list"><li>Send the WhatsApp message (or email it below).</li><li>We confirm your date, time and pick-up.</li>' +
        (link ? '<li>Pay securely by card using the payment link below.</li>' : '<li>We send you a secure card payment link (Visa or Mastercard).' + (s.kind === 'transfer' ? ' For transfers you can also pay by cash or card on the day.' : '') + '</li>') +
        '<li>Your driver meets you at the agreed time' + (s.needsFlight ? ', in the arrivals hall with a name sign.' : '.') + '</li></ol>' +
        '<div class="btn-row">' + (link ? '<a class="btn btn-gold" href="' + esc(link) + '" target="_blank" rel="noopener noreferrer">Pay securely by card</a>' : '') +
        '<a class="btn btn-wa" href="' + res.whatsappUrl + '" target="_blank" rel="noopener noreferrer">Open WhatsApp again</a><a class="btn btn-ghost" href="' + res.mailtoUrl + '">Send by email instead</a></div>';
      form.hidden = true; box.hidden = false; box.querySelector('h2').focus();
    });

    // prefill from the address bar (service, route, passengers, date only)
    var p = new URLSearchParams(location.search);
    if (p.get('service') && cfg.services[p.get('service')]) svcInputs.forEach(function (i) { i.checked = i.value === p.get('service'); });
    renderRoutes();
    if (p.get('route')) { var r = form.querySelector('input[name="route"][value="' + p.get('route') + '"]'); if (r) r.checked = true; }
    if (p.get('pax')) pax = Math.max(1, Math.min(16, +p.get('pax') || 2));
    if (p.get('date') && C.parse(p.get('date')) && p.get('date') >= C.todayISO()) dateIn.value = p.get('date');
    renderSummary();
    show(service() ? (p.get('service') ? 1 : 0) : 0, true);
    T.wizard = { show: show, values: values };
  }

  document.addEventListener('DOMContentLoaded', function () {
    $$('[data-quick-book]').forEach(initQuick);
    var w = $('form[data-wizard]'); if (w) initWizard(w);
  });
})(window.TSI = window.TSI || {});
