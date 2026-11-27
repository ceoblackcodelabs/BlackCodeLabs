/* Assertions for tests.html — plain browser JS, no tooling.
   If you change prices in config.js, update the expected numbers here too. */
(function (T) {
  'use strict';
  var C = T.calc, cfg = T.config, list = document.getElementById('results'), pass = 0, fail = 0;
  function t(name, actual, expected) {
    var ok = JSON.stringify(actual) === JSON.stringify(expected);
    var li = document.createElement('li'); li.className = ok ? 'pass' : 'fail';
    li.textContent = name + (ok ? '' : '  — expected ' + JSON.stringify(expected) + ', got ' + JSON.stringify(actual));
    list.appendChild(li); ok ? pass++ : fail++;
  }
  var TODAY = '2026-06-01';
  function q(o) { o.today = TODAY; return C.quote(o, cfg); }

  // passenger bands
  t('0 passengers: no band', C.band(0, cfg), null);
  t('1 passenger: 1–4 band', C.band(1, cfg), 'small');
  t('4 passengers: 1–4 band', C.band(4, cfg), 'small');
  t('5 passengers: 5–7 band', C.band(5, cfg), 'large');
  t('7 passengers: 5–7 band', C.band(7, cfg), 'large');
  t('8 passengers: price on request', C.band(8, cfg), 'request');

  // prices per vehicle
  t('Airport transfer, 2 pax = €160', q({ service: 'airport-transfer', pax: 2 }).eur, 160);
  t('Airport transfer, 6 pax = €210', q({ service: 'airport-transfer', pax: 6 }).eur, 210);
  t('Blue Lagoon one way, 4 pax = €160', q({ service: 'blue-lagoon', route: 'one-way', pax: 4 }).eur, 160);
  t('Blue Lagoon return, 5 pax = €450', q({ service: 'blue-lagoon', route: 'return', pax: 5 }).eur, 450);
  t('Golden Circle, 3 pax = €620', q({ service: 'golden-circle', pax: 3 }).eur, 620);
  t('South Coast round trip, 7 pax = €1,050', q({ service: 'south-coast', route: 'reykjavik-round-trip', pax: 7 }).eur, 1050);
  t('South Coast one way to Vík, 2 pax = €570', q({ service: 'south-coast', route: 'one-way-vik', pax: 2 }).eur, 570);
  t('Glacier Lagoon from Vík, 2 pax = €640', q({ service: 'glacier-lagoon', route: 'from-vik', pax: 2 }).eur, 640);
  t('Glacier Lagoon from Reykjavík, 5 pax = €1,450', q({ service: 'glacier-lagoon', route: 'from-reykjavik', pax: 5 }).eur, 1450);
  t('Unknown route falls back to first route', q({ service: 'glacier-lagoon', route: 'nope', pax: 2 }).eur, 640);
  t('8 passengers: on request', q({ service: 'golden-circle', pax: 8 }).onRequest, true);
  t('VIP: on request', q({ service: 'vip-custom', pax: 2 }).onRequest, true);
  t('"From" price Glacier Lagoon = €640', C.fromPrice('glacier-lagoon', cfg), 640);
  t('"From" price VIP = null', C.fromPrice('vip-custom', cfg), null);

  // ISK display
  t('€160 → 23,000 ISK (144/EUR, rounded to 100)', C.toIsk(160, cfg), 23000);
  t('€1,050 → 151,200 ISK', C.toIsk(1050, cfg), 151200);
  t('ISK format uses dots', C.money(23000, 'ISK'), '23.000 ISK');
  t('EUR format', C.money(1150, 'EUR'), '€1,150');

  // dates, times, flights
  t('Past date is rejected', q({ service: 'golden-circle', pax: 2, date: '2026-05-31' }).errors, ['That date is in the past.']);
  t('Today is accepted', q({ service: 'golden-circle', pax: 2, date: TODAY }).ok, true);
  t('Invalid date is rejected', C.parse('2026-02-30'), null);
  t('Time 09:15 valid', C.validTime('09:15'), true);
  t('Time 24:00 invalid', C.validTime('24:00'), false);
  t('Flight FI614 valid', C.validFlight('FI614'), true);
  t('Flight "W6 1784" valid', C.validFlight('W6 1784'), true);
  t('Flight "hello" invalid', C.validFlight('hello'), false);
  t('Bad flight blocks airport quote', q({ service: 'airport-transfer', pax: 2, flight: 'xx' }).ok, false);
  t('Empty flight allowed', q({ service: 'airport-transfer', pax: 2, flight: '' }).ok, true);

  // cancellation
  t('Transfer: free until 24 h before', C.freeCancelUntil('2026-07-10', '14:30', 'short', cfg), '2026-07-09 14:30');
  t('Tour: free until 5 days before', C.freeCancelUntil('2026-07-10', '08:00', 'long', cfg), '2026-07-05 08:00');
  t('Across a month end', C.freeCancelUntil('2026-08-02', '09:00', 'long', cfg), '2026-07-28 09:00');
  t('Quote carries the cancel date', q({ service: 'south-coast', pax: 2, date: '2026-07-10', time: '08:00' }).freeCancelUntil, '2026-07-05 08:00');

  var s = document.getElementById('summary');
  s.textContent = pass + ' passed, ' + fail + ' failed';
  s.className = fail ? 'bad' : 'ok';
})(window.TSI);
