/* =========================================================
   Booking panel (calendar + live quote + request),
   quick search, and the corporate / contact / review forms.
   ========================================================= */
(function (I) {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var C = I.calc, cfg = I.config;
  var ROOT = document.documentElement.getAttribute('data-root') || '';
  var MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December'];
  var DOW = ['Mo','Tu','We','Th','Fr','Sa','Su'];

  /* ---------- currency preference (shared across the site) ---------- */
  I.currency = function (set) {
    if (set) { try { localStorage.setItem('indigo-cur', set); } catch (e) {} document.dispatchEvent(new CustomEvent('indigo:currency', { detail: set })); return set; }
    var v = 'KES'; try { v = localStorage.getItem('indigo-cur') || 'KES'; } catch (e) {}
    return v;
  };

  /* ---------- blocked dates (data/blocked-dates.json) ---------- */
  var blockedP = null;
  I.loadBlocked = function () {
    if (blockedP) return blockedP;
    blockedP = (window.fetch && location.protocol !== 'file:' ? fetch(ROOT + cfg.blockedDatesUrl, { cache: 'no-store' }).then(function (r) { if (!r.ok) throw 0; return r.json(); })
      : Promise.reject()).catch(function () { return {}; });   // opened from disk: no availability data, all dates selectable
    return blockedP;
  };

  function fmtFull(s) { var d = C.parse(s); return d ? d.toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' }) : ''; }
  function fmtDate(s) { var d = C.parse(s); return d ? d.toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', timeZone: 'UTC' }) : ''; }

  /* ---------- calendar ---------- */
  function Calendar(el, onChange) {
    this.el = el; this.onChange = onChange; this.blocked = [];
    this.today = C.todayISO(); var t = C.parse(this.today);
    this.y = t.getUTCFullYear(); this.m = t.getUTCMonth();
    this.start = null; this.end = null;
    var self = this;
    el.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b || b.disabled) return;
      if (b.dataset.nav) { self.focusNav = b.dataset.nav; self.anim = +b.dataset.nav > 0 ? 'slide' : 'slide back'; self.m += +b.dataset.nav; if (self.m < 0) { self.m = 11; self.y--; } if (self.m > 11) { self.m = 0; self.y++; } self.render(); return; }
      if (b.dataset.date) self.pick(b.dataset.date);
    });
    el.addEventListener('keydown', function (e) {
      var b = e.target.closest('button[data-date]'); if (!b) return;
      var step = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7 }[e.key]; if (!step) return;
      e.preventDefault(); var t = C.addDays(b.dataset.date, step), nb = el.querySelector('[data-date="' + t + '"]');
      if (nb) nb.focus();
    });
  }
  Calendar.prototype.setBlocked = function (b) { this.blocked = b || []; this.render(); };
  Calendar.prototype.set = function (s, e) {
    this.start = s || null; this.end = e || null;
    if (s) { var d = C.parse(s); this.y = d.getUTCFullYear(); this.m = d.getUTCMonth(); }
    this.render();
  };
  Calendar.prototype.pick = function (d) {
    if (!this.start || this.end || d <= this.start) { this.start = d; this.end = null; }
    else if (C.rangeIsFree(this.start, d, this.blocked)) { this.end = d; }
    else { this.start = d; this.end = null; this.flash = 'Some nights in that range are booked — pick a new check-in.'; }
    this.render(); this.onChange(this.start, this.end);
  };
  Calendar.prototype.render = function () {
    var first = new Date(Date.UTC(this.y, this.m, 1)), offset = (first.getUTCDay() + 6) % 7;
    var days = new Date(Date.UTC(this.y, this.m + 1, 0)).getUTCDate();
    var t = C.parse(this.today), atStart = this.y === t.getUTCFullYear() && this.m === t.getUTCMonth();
    var h = '<div class="cal-head"><button type="button" data-nav="-1" aria-label="Previous month"' + (atStart ? ' disabled' : '') + '>‹</button><b>' + MONTHS[this.m] + ' ' + this.y + '</b><button type="button" data-nav="1" aria-label="Next month">›</button></div><div class="cal-grid' + (this.anim ? ' ' + this.anim : '') + '" role="grid">';
    DOW.forEach(function (d) { h += '<span class="dow" aria-hidden="true">' + d + '</span>'; });
    for (var i = 0; i < offset; i++) h += '<span></span>';
    for (var d = 1; d <= days; d++) {
      var s = this.y + '-' + String(this.m + 1).padStart(2, '0') + '-' + String(d).padStart(2, '0');
      var past = s < this.today;
      // a blocked night can still be a check-out day, so only block it as a start / in-between night
      var blocked = C.isBlocked(s, this.blocked) && !(this.start && !this.end && s > this.start && C.rangeIsFree(this.start, s, this.blocked));
      var cls = [past ? 'is-past' : '', s === this.today ? 'is-today' : '', s === this.start ? 'is-start' : '', s === this.end ? 'is-end' : '', (this.start && this.end && s > this.start && s < this.end) ? 'in-range' : ''].join(' ').trim();
      var label = fmtDate(s) + (blocked ? ', booked' : '') + (s === this.start ? ', check-in' : '') + (s === this.end ? ', check-out' : '');
      h += '<button type="button" data-date="' + s + '" class="' + cls + '" aria-label="' + label + '"' + (past || blocked ? ' disabled' : '') + (s === this.start || s === this.end ? ' aria-pressed="true"' : '') + '>' + d + '</button>';
    }
    h += '</div><div class="cal-legend"><span><i style="background:var(--c-purple)"></i>Your stay</span><span><i style="background:#ece9f2"></i>Unavailable</span></div>';
    this.el.innerHTML = h; this.anim = '';
    if (this.focusNav) { var nb = this.el.querySelector('[data-nav="' + this.focusNav + '"]'); if (nb && !nb.disabled) nb.focus(); this.focusNav = 0; }
  };

  /* ---------- booking panel ---------- */
  function Booking(form) {
    var self = this;
    this.form = form; this.fixedApt = form.dataset.apt || null;
    this.aptSel = $('[name="apt"]', form);
    this.status = $('[data-cal-status]', form);
    this.quoteEl = $('[data-quote]', form);
    this.cur = I.currency();
    this.guests = +($('[name="guests"]', form).value || 2);
    this.blockedAll = {};
    this.cal = new Calendar($('[data-calendar]', form), function (s, e) { $('[name="checkIn"]', form).value = s || ''; $('[name="checkOut"]', form).value = e || ''; self.update(); });

    // prefill from the address bar (apartment, dates, guests only — never personal data)
    var q = new URLSearchParams(location.search);
    if (this.aptSel && q.get('apt') && cfg.apartments[q.get('apt')]) this.aptSel.value = q.get('apt');
    if (q.get('guests')) this.guests = Math.max(1, Math.min(12, +q.get('guests') || 2));
    var qi = q.get('in'), qo = q.get('out');
    if (qi && C.parse(qi) && qi >= C.todayISO()) { $('[name="checkIn"]', form).value = qi; if (qo && C.parse(qo) && qo > qi) $('[name="checkOut"]', form).value = qo; }
    this.cal.set($('[name="checkIn"]', form).value, $('[name="checkOut"]', form).value);

    if (this.aptSel) this.aptSel.addEventListener('change', function () { self.applyBlocked(); self.update(); });
    form.addEventListener('click', function (e) {
      var g = e.target.closest('[data-guests]');
      if (g) { self.guests = Math.max(1, Math.min(12, self.guests + (+g.dataset.guests))); self.update(); }
      var c = e.target.closest('[data-cur]');
      if (c) { I.currency(c.dataset.cur); }
    });
    var lh = $('[name="lateHours"]', form); if (lh) lh.addEventListener('change', function () { self.update(); });
    document.addEventListener('indigo:currency', function (e) { self.cur = e.detail; self.update(); });
    form.addEventListener('submit', function (e) { e.preventDefault(); self.submit(); });
    $$('input,textarea', form).forEach(function (i) { i.addEventListener('input', function () { var f = i.closest('.field'); if (f) f.classList.remove('has-error'); }); });

    I.loadBlocked().then(function (b) { self.blockedAll = b || {}; self.applyBlocked(); self.update(); });
    this.cal.render(); this.update();
  }
  Booking.prototype.apt = function () { return this.fixedApt || (this.aptSel && this.aptSel.value) || ''; };
  Booking.prototype.applyBlocked = function () { this.cal.setBlocked(this.blockedAll[this.apt()] || []); };
  Booking.prototype.values = function () {
    var f = this.form;
    return { apt: this.apt(), checkIn: $('[name="checkIn"]', f).value, checkOut: $('[name="checkOut"]', f).value, guests: this.guests,
             lateHours: $('[name="lateHours"]', f) ? $('[name="lateHours"]', f).value : 0, blocked: this.blockedAll[this.apt()] || [] };
  };
  Booking.prototype.update = function () {
    var f = this.form, v = this.values(), a = cfg.apartments[v.apt];
    $('[name="guests"]', f).value = this.guests;
    var go = $('[data-guests-out]', f); if (go) go.textContent = this.guests + (this.guests === 1 ? ' guest' : ' guests');
    $$('[data-cur]', f).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.cur === this.cur); }, this);
    var s = v.checkIn, e = v.checkOut, n = C.nightsBetween(s, e);
    if (this.status) this.status.textContent = s ? (e ? fmtDate(s) + ' → ' + fmtDate(e) + ' · ' + n + ' night' + (n === 1 ? '' : 's') : 'Check-in ' + fmtDate(s) + ' — now pick your check-out date') : (this.cal.flash || 'Tap your check-in date, then your check-out date.');
    this.cal.flash = '';
    var q = C.quote(v, cfg), cur = this.cur, k = cur === 'USD' ? 'usd' : 'kes', h = '';
    this.last = q;
    if (!a) h = '<p class="q-empty">Choose an apartment to see the price.</p>';
    else if (!s || !e) h = a.nightly ? '<div class="quote-row"><span>Nightly rate</span><b>' + C.money(a.nightly[k] != null ? a.nightly[k] : a.nightly.kes / cfg.fxKesPerUsd, cur) + '</b></div><p class="q-empty">Pick your dates to see the exact total. 15% off 7+ nights, 30% off 30+ nights.</p>' : '<p class="q-empty">' + a.name + ' rates are shared on request. Send your dates and we’ll reply with a quote.</p>';
    else if (!q.ok) h = '<p class="q-empty" role="alert">' + q.errors.join(' ') + '</p>';
    else if (q.onRequest) h = '<p class="q-empty">' + n + ' night' + (n === 1 ? '' : 's') + ' at ' + a.name + '. We’ll reply with the price for your dates.</p>';
    else {
      h = '<div class="quote-row"><span>' + C.money(q.nightly[k], cur) + ' × ' + q.nights + ' night' + (q.nights === 1 ? '' : 's') + '</span><span>' + C.money(q.subtotal[k], cur) + '</span></div>';
      if (q.discount.percent) h += '<div class="quote-row discount"><span>' + q.discount.label + ' −' + q.discount.percent + '%</span><span>−' + C.money(q.discount[k], cur) + '</span></div>';
      if (q.lateFee.hours) h += '<div class="quote-row"><span>Late check-out (' + q.lateFee.hours + ' h)</span><span>' + C.money(q.lateFee[k], cur) + '</span></div>';
      h += '<div class="quote-total"><span>Total</span><b class="bump">' + C.money(q.total[k], cur) + '</b></div>';
    }
    this.quoteEl.innerHTML = h;
    var mb = $('[data-mobile-price]'); if (mb && a && a.nightly) mb.textContent = C.money(a.nightly[k] != null ? a.nightly[k] : a.nightly.kes / cfg.fxKesPerUsd, cur);
  };
  Booking.prototype.submit = function () {
    var f = this.form, ok = true, v = this.values(), q = C.quote(v, cfg);
    if ($('[name="website"]', f).value) return;               // honeypot: silently ignore bots
    $$('[data-required]', f).forEach(function (i) {
      var bad = !i.value.trim() || (i.type === 'email' && i.value && !/^\S+@\S+\.\S+$/.test(i.value)) || (i.type === 'tel' && i.value.replace(/\D/g, '').length < 9);
      i.closest('.field').classList.toggle('has-error', bad); if (bad) ok = false;
    });
    if (!q.ok) { ok = false; this.update(); I.toast && I.toast(q.errors[0] || 'Check your dates.'); var c = $('[data-calendar]', f); if (c) c.scrollIntoView({ behavior: 'smooth', block: 'center' }); return; }
    if (!ok) { I.toast && I.toast('Please complete the highlighted fields.'); var b = $('.has-error input,.has-error textarea', f); if (b) b.focus(); return; }
    var cur = this.cur, k = cur === 'USD' ? 'usd' : 'kes';
    var data = {
      Apartment: cfg.apartments[v.apt].name, 'Check-in': fmtFull(v.checkIn) + ' (from ' + cfg.checkInFrom + ')', 'Check-out': fmtFull(v.checkOut) + ' (by ' + cfg.checkOutBy + ')',
      Nights: q.nights, Guests: v.guests,
      'Quoted total': q.onRequest ? 'Price on request' : C.money(q.total[k], cur) + (q.discount.percent ? ' (incl. ' + q.discount.percent + '% ' + q.discount.kind + ' discount)' : ''),
      'Late check-out': q.lateFee && q.lateFee.hours ? q.lateFee.hours + ' h' : '',
      Name: $('[name="name"]', f).value.trim(), Phone: $('[name="phone"]', f).value.trim(), Email: ($('[name="email"]', f) || {}).value || '',
      Notes: ($('[name="notes"]', f) || {}).value || '', website: ''
    };
    var res = I.api.submitForm('booking', data);
    window.open(res.whatsappUrl, '_blank', 'noopener');
    var box = f.parentElement.querySelector('[data-booking-success]');
    if (box) {
      var dep = cfg.deposit.mpesa;
      var payLine = dep ? (dep.paybill ? 'Pay the deposit by M-Pesa to Paybill <b>' + dep.paybill + '</b>, account <b>' + (dep.account || 'your name') + '</b>.' : 'Pay the deposit by M-Pesa to Till <b>' + dep.till + '</b>.') : 'We’ll reply with the M-Pesa details for your deposit.';
      box.innerHTML = '<div class="tick"><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg></div><h2 tabindex="-1">Your request is ready to send</h2>' +
        '<p class="muted" style="margin-top:.5rem">WhatsApp has opened with your request for <b>' + data.Apartment + '</b>, ' + data.Nights + ' night' + (data.Nights === 1 ? '' : 's') + (q.onRequest ? '' : ', ' + data['Quoted total']) + '. Tap send in WhatsApp to reach Ruth and the team.</p>' +
        '<ol class="steps-list"><li>Send the WhatsApp message (or email us below).</li><li>We confirm availability, usually within minutes.</li><li>' + payLine + '</li><li>Your booking is confirmed once the deposit is received. Check-in from ' + cfg.checkInFrom + '.</li></ol>' +
        '<div style="display:flex;gap:.6rem;flex-wrap:wrap"><a class="btn btn-wa" href="' + res.whatsappUrl + '" target="_blank" rel="noopener noreferrer">Open WhatsApp again</a><a class="btn btn-ghost" href="' + res.mailtoUrl + '">Send by email instead</a><button type="button" class="btn btn-ghost" data-new-request>New request</button></div>';
      f.hidden = true; box.hidden = false; var hh = box.querySelector('h2'); if (hh) hh.focus();
      box.querySelector('[data-new-request]').addEventListener('click', function () { box.hidden = true; f.hidden = false; });
    }
  };

  /* ---------- quick search bar (home): calendar popover + guests + live "from" price ---------- */
  function initQuick(form) {
    var pop = $('[data-q-pop]', form), trig = $('[data-q-dates]', form), lbl = $('[data-q-dates-label]', form);
    var nightsEl = $('[data-q-nights]', form), apt = form.elements.apt, guests = 2, blockedAll = {};
    var cal = new Calendar($('[data-calendar]', pop), function (s, e) {
      form.elements['in'].value = s || ''; form.elements.out.value = e || '';
      var n = C.nightsBetween(s, e);
      lbl.textContent = s ? (e ? fmtDate(s) + ' → ' + fmtDate(e) : fmtDate(s) + ' → …') : 'Add your dates';
      trig.classList.toggle('has-value', !!s);
      nightsEl.textContent = s && e ? n + ' night' + (n === 1 ? '' : 's') + (n >= cfg.discounts.monthly.minNights ? ' · ' + cfg.discounts.monthly.percent + '% off' : n >= cfg.discounts.weekly.minNights ? ' · ' + cfg.discounts.weekly.percent + '% off' : '') : (s ? 'Now pick your check-out date' : 'Pick check-in, then check-out');
      if (s && e) setTimeout(close, 450);
    });
    /* open popovers upwards when there isn't room below */
    function flip(el) {
      el.classList.remove('is-up');
      var r = el.parentElement.getBoundingClientRect(), need = el.offsetHeight + 24;
      if (innerHeight - r.bottom < need && r.top > need) el.classList.add('is-up');
    }
    function open() { pop.hidden = false; flip(pop); requestAnimationFrame(function () { pop.classList.add('is-open'); }); trig.setAttribute('aria-expanded', 'true'); var b = $('button[data-date]:not([disabled])', pop); if (b) b.focus(); }
    function close() { pop.classList.remove('is-open'); trig.setAttribute('aria-expanded', 'false'); setTimeout(function () { if (!pop.classList.contains('is-open')) pop.hidden = true; }, 220); }
    trig.addEventListener('click', function () { pop.hidden ? open() : close(); });
    $('[data-q-done]', form).addEventListener('click', function () { close(); trig.focus(); });
    document.addEventListener('click', function (e) { if (!pop.hidden && e.target.isConnected && !e.target.closest('.q-dates')) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pop.hidden) { close(); trig.focus(); } });
    function hint() {
      var a = cfg.apartments[apt.value], h = $('[data-q-hint]');
      if (!h || !a) return;
      var cur = I.currency(), k = cur === 'USD' ? 'usd' : 'kes';
      h.innerHTML = a.nightly ? 'From <b>' + C.money(a.nightly[k] != null ? a.nightly[k] : a.nightly.kes / cfg.fxKesPerUsd, cur) + '</b> a night at ' + a.name : a.name + ': rates on request';
      h.classList.remove('flash'); void h.offsetWidth; h.classList.add('flash');
      cal.setBlocked(blockedAll[apt.value] || []);
    }
    apt.addEventListener('change', hint);
    /* custom apartment dropdown (styled like the calendar popover) */
    var aBtn = $('[data-q-apt]', form), aList = $('#q-apt-list', form), aLbl = $('[data-q-apt-label]', form);
    if (aBtn && aList) {
      var opts = $$('[role="option"]', aList);
      var openList = function () {
        if (!pop.hidden) close();
        aList.hidden = false; flip(aList); requestAnimationFrame(function () { aList.classList.add('is-open'); });
        aBtn.setAttribute('aria-expanded', 'true');
        (aList.querySelector('[aria-selected="true"]') || opts[0]).focus();
      };
      var closeList = function (refocus) {
        aList.classList.remove('is-open'); aBtn.setAttribute('aria-expanded', 'false');
        setTimeout(function () { if (!aList.classList.contains('is-open')) aList.hidden = true; }, 200);
        if (refocus) aBtn.focus();
      };
      var choose = function (o) {
        opts.forEach(function (x) { x.setAttribute('aria-selected', String(x === o)); });
        apt.value = o.dataset.value; aLbl.textContent = o.dataset.label;
        apt.dispatchEvent(new Event('change')); closeList(true);
      };
      aBtn.addEventListener('click', function () { aList.hidden ? openList() : closeList(); });
      aList.addEventListener('click', function (e) { var o = e.target.closest('[role="option"]'); if (o) choose(o); });
      aList.addEventListener('keydown', function (e) {
        var i = opts.indexOf(document.activeElement);
        if (e.key === 'ArrowDown') { e.preventDefault(); opts[Math.min(opts.length - 1, i + 1)].focus(); }
        else if (e.key === 'ArrowUp') { e.preventDefault(); opts[Math.max(0, i - 1)].focus(); }
        else if (e.key === 'Home') { e.preventDefault(); opts[0].focus(); }
        else if (e.key === 'End') { e.preventDefault(); opts[opts.length - 1].focus(); }
        else if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); if (i > -1) choose(opts[i]); }
        else if (e.key === 'Escape' || e.key === 'Tab') { closeList(e.key === 'Escape'); }
      });
      aBtn.addEventListener('keydown', function (e) { if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); openList(); } });
      document.addEventListener('click', function (e) { if (!aList.hidden && e.target.isConnected && !e.target.closest('.q-apt')) closeList(); });
      trig.addEventListener('click', function () { if (!aList.hidden) closeList(); });
    }
    form.addEventListener('click', function (e) {
      var g = e.target.closest('[data-q-guests]'); if (!g) return;
      guests = Math.max(1, Math.min(12, guests + (+g.dataset.qGuests)));
      form.elements.guests.value = guests; $('[data-q-guests-out]', form).textContent = guests + (guests === 1 ? ' guest' : ' guests');
    });
    I.loadBlocked().then(function (b) { blockedAll = b || {}; hint(); });
    cal.render(); hint();
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.elements['in'].value || !form.elements.out.value) { open(); I.toast && I.toast('Choose your check-in and check-out dates.'); return; }
      var p = new URLSearchParams();
      ['apt', 'in', 'out', 'guests'].forEach(function (k) { var el = form.elements[k]; if (el && el.value) p.set(k, el.value); });
      location.href = ROOT + 'book-now/index.html?' + p.toString() + '#booking';
    });
  }

  /* ---------- generic forms: corporate / contact / review ---------- */
  function initForm(form) {
    var type = form.dataset.form;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.elements.website && form.elements.website.value) return;
      var ok = true, data = {};
      $$('[data-required]', form).forEach(function (i) {
        var bad = (i.type === 'radio') ? !form.querySelector('input[name="' + i.name + '"]:checked') : (!i.value.trim() || (i.type === 'email' && !/^\S+@\S+\.\S+$/.test(i.value)) || (i.type === 'checkbox' && !i.checked));
        var fld = i.closest('.field'); if (fld) fld.classList.toggle('has-error', bad); if (bad) ok = false;
      });
      if (!ok) { I.toast && I.toast('Please complete the highlighted fields.'); return; }
      $$('[data-label]', form).forEach(function (i) {
        if (i.type === 'radio' && !i.checked) return;
        if (i.type === 'checkbox') { if (i.checked) data[i.dataset.label] = 'Yes'; return; }
        if (i.value.trim()) data[i.dataset.label] = i.value.trim();
      });
      var res = I.api.submitForm(type, data);
      window.open(res.whatsappUrl, '_blank', 'noopener');
      var box = form.parentElement.querySelector('[data-form-success]');
      if (box) {
        box.innerHTML = '<div class="tick"><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg></div><h2 tabindex="-1">' + (type === 'review' ? 'Thank you for your review' : 'Thank you — almost there') + '</h2><p class="muted" style="margin:.5rem 0 1rem">' +
          (type === 'review' ? 'WhatsApp has opened with your review. Send it and we’ll add it to the Wall of Love once it’s checked.' : 'WhatsApp has opened with your message. Tap send and Ruth and the team will reply shortly.') +
          '</p><div style="display:flex;gap:.6rem;flex-wrap:wrap"><a class="btn btn-wa" href="' + res.whatsappUrl + '" target="_blank" rel="noopener noreferrer">Open WhatsApp again</a><a class="btn btn-ghost" href="' + res.mailtoUrl + '">Send by email instead</a></div>';
        form.hidden = true; box.hidden = false; var hh = box.querySelector('h2'); if (hh) hh.focus();
      }
    });
    $$('input,textarea,select', form).forEach(function (i) { i.addEventListener('input', function () { var f = i.closest('.field'); if (f) f.classList.remove('has-error'); }); });
  }

  I.forms = { Calendar: Calendar, Booking: Booking };
  document.addEventListener('DOMContentLoaded', function () {
    $$('form[data-booking]').forEach(function (f) { new Booking(f); });
    $$('form[data-quick]').forEach(initQuick);
    $$('form[data-form]').forEach(initForm);
  });
})(window.INDIGO = window.INDIGO || {});
