/* =========================================================
   Price and date logic. Pure functions, no page access,
   so they can be tested in tests.html.
   ========================================================= */
(function (I) {
  'use strict';
  var DAY = 86400000;

  /* 'YYYY-MM-DD' -> Date at UTC midnight (avoids time-zone drift) */
  function parse(s) {
    if (!s || !/^\d{4}-\d{2}-\d{2}$/.test(s)) return null;
    var p = s.split('-').map(Number), d = new Date(Date.UTC(p[0], p[1] - 1, p[2]));
    return (d.getUTCMonth() === p[1] - 1) ? d : null;
  }
  function iso(d) { return d.toISOString().slice(0, 10); }
  function addDays(s, n) { var d = parse(s); d.setTime(d.getTime() + n * DAY); return iso(d); }
  function todayISO(now) { var d = now || new Date(); return iso(new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()))); }

  function nightsBetween(a, b) {
    var x = parse(a), y = parse(b);
    if (!x || !y) return 0;
    return Math.round((y - x) / DAY);
  }

  function discountFor(nights, cfg) {
    var d = cfg.discounts;
    if (nights >= d.monthly.minNights) return { percent: d.monthly.percent, label: d.monthly.label, kind: 'monthly' };
    if (nights >= d.weekly.minNights) return { percent: d.weekly.percent, label: d.weekly.label, kind: 'weekly' };
    return { percent: 0, label: '', kind: 'none' };
  }

  /* blocked: array of {from:'YYYY-MM-DD', to:'YYYY-MM-DD'} — both nights inclusive */
  function isBlocked(dateStr, blocked) {
    for (var i = 0; i < (blocked || []).length; i++) {
      var r = blocked[i];
      if (dateStr >= r.from && dateStr <= (r.to || r.from)) return true;
    }
    return false;
  }
  /* a stay uses the nights checkIn .. checkOut-1 */
  function rangeIsFree(checkIn, checkOut, blocked) {
    var n = nightsBetween(checkIn, checkOut);
    for (var i = 0; i < n; i++) if (isBlocked(addDays(checkIn, i), blocked)) return false;
    return true;
  }

  function lateFee(hours, cfg) {
    var billable = Math.max(0, (Number(hours) || 0) - cfg.lateCheckout.graceHours);
    var usd = billable * cfg.lateCheckout.feeUsdPerHour;
    return { hours: billable, usd: usd, kes: Math.round(usd * cfg.fxKesPerUsd) };
  }

  function round2(n) { return Math.round(n * 100) / 100; }

  /* Main quote. opts: {apt, checkIn, checkOut, guests, lateHours, blocked, today} */
  function quote(opts, cfg) {
    cfg = cfg || I.config;
    var a = cfg.apartments[opts.apt];
    var res = { ok: false, errors: [], nights: 0, onRequest: false };
    if (!a) { res.errors.push('Choose an apartment.'); return res; }
    res.apartment = a.name;
    if (!opts.checkIn || !opts.checkOut) { res.errors.push('Choose your check-in and check-out dates.'); return res; }
    if (!parse(opts.checkIn) || !parse(opts.checkOut)) { res.errors.push('Those dates are not valid.'); return res; }
    var today = opts.today || todayISO();
    if (opts.checkIn < today) res.errors.push('Check-in cannot be in the past.');
    var n = nightsBetween(opts.checkIn, opts.checkOut);
    if (n < 1) res.errors.push('Check-out must be after check-in.');
    var g = Number(opts.guests) || 1;
    if (a.maxGuests && g > a.maxGuests) res.errors.push(a.name + ' sleeps up to ' + a.maxGuests + ' guests.');
    if (n >= 1 && !rangeIsFree(opts.checkIn, opts.checkOut, opts.blocked)) res.errors.push('Some of those nights are already booked. Please choose other dates.');
    res.nights = Math.max(0, n);
    if (res.errors.length) return res;

    if (!a.nightly) { res.ok = true; res.onRequest = true; return res; }
    var kes = a.nightly.kes, usd = a.nightly.usd != null ? a.nightly.usd : round2(kes / cfg.fxKesPerUsd);
    var disc = discountFor(n, cfg);
    var subK = kes * n, subU = usd * n;
    var dK = Math.round(subK * disc.percent / 100), dU = round2(subU * disc.percent / 100);
    var lf = lateFee(opts.lateHours, cfg);
    res.ok = true;
    res.nightly = { kes: kes, usd: usd };
    res.subtotal = { kes: subK, usd: round2(subU) };
    res.discount = { percent: disc.percent, label: disc.label, kind: disc.kind, kes: dK, usd: dU };
    res.lateFee = lf;
    res.total = { kes: subK - dK + lf.kes, usd: round2(subU - dU + lf.usd) };
    return res;
  }

  function money(n, cur) {
    if (cur === 'USD') return 'US$' + Math.round(n).toLocaleString('en-US');
    return 'KES ' + Math.round(n).toLocaleString('en-KE');
  }

  I.calc = { parse: parse, iso: iso, addDays: addDays, todayISO: todayISO, nightsBetween: nightsBetween, discountFor: discountFor,
             isBlocked: isBlocked, rangeIsFree: rangeIsFree, lateFee: lateFee, quote: quote, money: money };
})(window.INDIGO = window.INDIGO || {});
