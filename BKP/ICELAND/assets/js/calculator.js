/* =========================================================
   Price and date logic. Pure functions with no page access,
   so they can be tested in tests.html.
   ========================================================= */
(function (T) {
  'use strict';
  var HOUR = 3600000;

  /* 'YYYY-MM-DD' -> Date (UTC midnight), null if invalid */
  function parse(s) {
    if (!s || !/^\d{4}-\d{2}-\d{2}$/.test(s)) return null;
    var p = s.split('-').map(Number), d = new Date(Date.UTC(p[0], p[1] - 1, p[2]));
    return d.getUTCMonth() === p[1] - 1 ? d : null;
  }
  function iso(d) { return d.toISOString().slice(0, 10); }
  function todayISO(now) { var d = now || new Date(); return iso(new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()))); }
  function validTime(t) { return /^([01]\d|2[0-3]):[0-5]\d$/.test(t || ''); }

  /* passenger group: 'small' (1–4), 'large' (5–7), 'request' (8+) or null */
  function band(pax, cfg) {
    var n = Number(pax);
    if (!n || n < 1) return null;
    if (n <= cfg.bands.small.max) return 'small';
    if (n <= cfg.bands.large.max) return 'large';
    return 'request';
  }

  function toIsk(eur, cfg) { var r = cfg.iskRounding || 1; return Math.round(eur * cfg.iskPerEur / r) * r; }

  /* flight numbers like FI614, FI 614, W61234, NO2702 */
  function validFlight(f) { return /^[A-Z0-9]{2}\s?\d{1,4}[A-Z]?$/i.test((f || '').trim()); }

  /* last moment for a free cancellation (pick-up time minus the policy hours), as an ISO-like string */
  function freeCancelUntil(date, time, policy, cfg) {
    var d = parse(date); if (!d || !validTime(time)) return null;
    var t = time.split(':').map(Number);
    var pickup = Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate(), t[0], t[1]);   // Iceland is UTC all year
    var until = new Date(pickup - cfg.cancellation[policy].hours * HOUR);
    return until.toISOString().slice(0, 16).replace('T', ' ');
  }

  /* opts: { service, route, pax, date, time, flight, today } */
  function quote(opts, cfg) {
    cfg = cfg || T.config;
    var s = cfg.services[opts.service], res = { ok: false, errors: [], onRequest: false };
    if (!s) { res.errors.push('Choose a tour or transfer.'); return res; }
    var r = s.routes.filter(function (x) { return x.id === opts.route; })[0] || s.routes[0];
    res.service = s.name; res.route = r.label; res.routeId = r.id; res.duration = r.duration; res.policy = s.policy;
    res.cancellation = cfg.cancellation[s.policy].text;
    var b = band(opts.pax, cfg);
    if (!b) res.errors.push('Choose the number of passengers.');
    res.band = b;
    if (opts.date !== undefined) {
      if (!parse(opts.date)) res.errors.push('Choose a date.');
      else if (opts.date < (opts.today || todayISO())) res.errors.push('That date is in the past.');
    }
    if (opts.time !== undefined && !validTime(opts.time)) res.errors.push('Choose a pick-up time.');
    if (s.needsFlight && opts.flight !== undefined && opts.flight !== '' && !validFlight(opts.flight)) res.errors.push('That flight number doesn’t look right (for example FI614).');
    if (res.errors.length) return res;
    res.ok = true;
    if (b === 'request' || !r.price) { res.onRequest = true; res.reason = b === 'request' ? 'More than ' + cfg.maxPassengers + ' passengers needs a larger vehicle.' : 'This trip is priced to your plans.'; return res; }
    res.eur = r.price[b];
    res.isk = toIsk(res.eur, cfg);
    res.bandLabel = cfg.bands[b].label;
    if (opts.date && opts.time) res.freeCancelUntil = freeCancelUntil(opts.date, opts.time, s.policy, cfg);
    return res;
  }

  /* lowest price of a service ("from" price), or null */
  function fromPrice(serviceId, cfg) {
    cfg = cfg || T.config;
    var s = cfg.services[serviceId], min = null;
    if (!s) return null;
    s.routes.forEach(function (r) { if (r.price && (min === null || r.price.small < min)) min = r.price.small; });
    return min;
  }

  function money(n, cur) {
    if (cur === 'ISK') return Math.round(n).toLocaleString('en-GB').replace(/,/g, '.') + ' ISK';
    return '€' + Math.round(n).toLocaleString('en-GB');
  }

  T.calc = { parse: parse, iso: iso, todayISO: todayISO, validTime: validTime, band: band, toIsk: toIsk, validFlight: validFlight,
             freeCancelUntil: freeCancelUntil, quote: quote, fromPrice: fromPrice, money: money };
})(window.TSI = window.TSI || {});
