"""One-off: adapt the shared UI scripts (copied from the Indigo build) to Travel Service Iceland."""
import os
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda *p: os.path.join(SITE, *p)

s = open(J('assets/js/api.js')).read()
s = s.replace(' — Indigo Luxury Residences*', ' — Travel Service Iceland*')
s = s.replace("var TITLES = { booking: 'Booking request', corporate: 'Corporate / long-stay enquiry', contact: 'Website enquiry', review: 'Guest review (please moderate)' };",
              "var TITLES = { booking: 'Booking request', contact: 'Website enquiry', custom: 'Custom trip enquiry' };")
s = s.replace("var ENDPOINTS = { booking: '/bookings/', corporate: '/enquiries/', contact: '/enquiries/', review: '/reviews/' };",
              "var ENDPOINTS = { booking: '/bookings/', contact: '/enquiries/', custom: '/enquiries/' };")
open(J('assets/js/api.js'), 'w').write(s)

s = open(J('assets/js/assistant.js')).read()
s = s.replace("|| 'your apartments';", "|| 'a tour or transfer';")
s = s.replace("'Hello Indigo Luxury Residences, I\\u2019d like to ask about ' + ctx + '.'", "'Hello Ruth, I\\u2019d like to ask about ' + ctx + '.'")
s = s.replace("'Chat with Indigo'", "'Chat with Travel Service Iceland'").replace('<b>Indigo assistant</b>', '<b>Travel assistant</b>')
s = s.replace('Karibu! Ask me about rates, dates, check-in or the area.', 'Hi! Ask me about prices, pick-ups, tours or the weather.')
open(J('assets/js/assistant.js'), 'w').write(s)

s = open(J('assets/js/main.js')).read()
a = s.index('    /* live price labels'); b = s.index('    /* apartments filter */')
new = '''    /* live prices: <span data-price="service-id"> ("from" price) or with data-route + data-band */
    function renderPrices() {
      var cur = TSI.currency ? TSI.currency() : 'EUR';
      $$('[data-price]').forEach(function (el) {
        var s = cfg.services[el.dataset.price]; if (!s) return;
        var eur;
        if (el.dataset.route) { var r = s.routes.filter(function (x) { return x.id === el.dataset.route; })[0]; if (!r || !r.price) return; eur = r.price[el.dataset.band || 'small']; }
        else { eur = TSI.calc.fromPrice(el.dataset.price, cfg); if (eur === null) return; }
        el.textContent = TSI.calc.money(cur === 'ISK' ? TSI.calc.toIsk(eur, cfg) : eur, cur);
      });
      $$('[data-cur-toggle] [data-cur]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.cur === cur)); });
    }
    document.addEventListener('click', function (e) { var b = e.target.closest('[data-cur-toggle] [data-cur]'); if (b) TSI.currency(b.dataset.cur); });
    document.addEventListener('tsi:currency', renderPrices);
    renderPrices();

    /* tours filter (day tours index) */
    var tlist = $('#tourList');
    if (tlist) {
      var tf = $('#tourFilters'), tcards = $$('[data-tour-card]', tlist);
      tf.addEventListener('click', function (e) {
        var b = e.target.closest('[data-f]'); if (!b) return;
        $$('[data-f]', tf).forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        tcards.forEach(function (c) { c.hidden = !(b.dataset.f === 'all' || c.dataset.kind.indexOf(b.dataset.f) > -1); });
      });
    }

'''
s = s[:a] + new + s[b:]
a = s.index('    /* apartments filter */'); b = s.index('    /* copy link')
s = s[:a] + s[b:]
open(J('assets/js/main.js'), 'w').write(s)
print('patched')
