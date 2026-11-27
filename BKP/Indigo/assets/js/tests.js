/* Assertions for tests.html — plain browser JS, no tooling. */
(function (I) {
  'use strict';
  var C = I.calc, cfg = I.config, list = document.getElementById('results'), pass = 0, fail = 0;
  function t(name, actual, expected) {
    var ok = JSON.stringify(actual) === JSON.stringify(expected);
    var li = document.createElement('li'); li.className = ok ? 'pass' : 'fail';
    li.textContent = name + (ok ? '' : '  — expected ' + JSON.stringify(expected) + ', got ' + JSON.stringify(actual));
    list.appendChild(li); ok ? pass++ : fail++;
  }
  var TODAY = '2026-01-10';
  function q(o) { o.today = TODAY; return C.quote(o, cfg); }

  // dates
  t('nights: 3 nights', C.nightsBetween('2026-03-01', '2026-03-04'), 3);
  t('nights: across a month end', C.nightsBetween('2026-01-30', '2026-02-02'), 3);
  t('nights: across a year end', C.nightsBetween('2026-12-30', '2027-01-02'), 3);
  t('nights: leap day 2028', C.nightsBetween('2028-02-28', '2028-03-01'), 2);
  t('invalid date is rejected', C.parse('2026-02-30'), null);

  // discount tiers
  t('6 nights: no discount', C.discountFor(6, cfg).percent, 0);
  t('7 nights: weekly 15%', C.discountFor(7, cfg).percent, 15);
  t('29 nights: weekly 15%', C.discountFor(29, cfg).percent, 15);
  t('30 nights: monthly 30%', C.discountFor(30, cfg).percent, 30);

  // Oak Classic: KES 12,000 / US$88 a night
  var o3 = q({ apt: 'oak-classic-residency', checkIn: '2026-03-01', checkOut: '2026-03-04', guests: 2 });
  t('Oak 3 nights total KES 36,000', o3.total.kes, 36000);
  t('Oak 3 nights total US$264', o3.total.usd, 264);
  var o7 = q({ apt: 'oak-classic-residency', checkIn: '2026-03-01', checkOut: '2026-03-08', guests: 4 });
  t('Oak 7 nights (15% off) KES 71,400', o7.total.kes, 71400);
  t('Oak 7 nights (15% off) US$523.60', o7.total.usd, 523.6);
  var o30 = q({ apt: 'oak-classic-residency', checkIn: '2026-03-01', checkOut: '2026-03-31', guests: 6 });
  t('Oak 30 nights (30% off) KES 252,000', o30.total.kes, 252000);
  t('Oak 30 nights (30% off) US$1,848', o30.total.usd, 1848);

  // Neptune: KES 10,000 / US$75 a night
  var n7 = q({ apt: 'neptune-residency', checkIn: '2026-04-01', checkOut: '2026-04-08', guests: 2 });
  t('Neptune 7 nights KES 59,500', n7.total.kes, 59500);
  var n30 = q({ apt: 'neptune-residency', checkIn: '2026-04-01', checkOut: '2026-05-01', guests: 2 });
  t('Neptune 30 nights KES 210,000', n30.total.kes, 210000);
  t('Neptune 30 nights US$1,575', n30.total.usd, 1575);

  // late check-out: 1 grace hour, then US$20/hour
  t('late check-out 1 h is free', C.lateFee(1, cfg).usd, 0);
  t('late check-out 3 h = US$40', C.lateFee(3, cfg).usd, 40);
  var oL = q({ apt: 'oak-classic-residency', checkIn: '2026-03-01', checkOut: '2026-03-03', guests: 2, lateHours: 3 });
  t('late fee added to total (USD)', oL.total.usd, 88 * 2 + 40);
  t('late fee added to total (KES at fx)', oL.total.kes, 24000 + 40 * cfg.fxKesPerUsd);

  // validation
  t('guests over the limit is an error', q({ apt: 'oak-classic-residency', checkIn: '2026-03-01', checkOut: '2026-03-03', guests: 7 }).ok, false);
  t('check-out before check-in is an error', q({ apt: 'oak-classic-residency', checkIn: '2026-03-05', checkOut: '2026-03-03', guests: 2 }).ok, false);
  t('past check-in is an error', q({ apt: 'oak-classic-residency', checkIn: '2026-01-01', checkOut: '2026-01-03', guests: 2 }).ok, false);
  t('unknown apartment is an error', q({ apt: 'nope', checkIn: '2026-03-01', checkOut: '2026-03-03' }).ok, false);

  // blocked dates
  var bl = [{ from: '2026-03-10', to: '2026-03-12' }];
  t('night inside a blocked range is blocked', C.isBlocked('2026-03-11', bl), true);
  t('stay overlapping blocked nights is refused', C.rangeIsFree('2026-03-08', '2026-03-11', bl), false);
  t('check-out on the first blocked night is allowed', C.rangeIsFree('2026-03-07', '2026-03-10', bl), true);
  t('check-in the morning after a blocked range is allowed', C.rangeIsFree('2026-03-13', '2026-03-15', bl), true);
  t('quote refuses blocked dates', q({ apt: 'oak-classic-residency', checkIn: '2026-03-09', checkOut: '2026-03-11', guests: 2, blocked: bl }).ok, false);

  // apartments without published rates
  var a = q({ apt: 'astoria-residency', checkIn: '2026-03-01', checkOut: '2026-03-04', guests: 2 });
  t('Astoria: valid request, price on request', [a.ok, a.onRequest], [true, true]);

  // money formatting
  t('format KES', C.money(71400, 'KES'), 'KES 71,400');
  t('format USD', C.money(523.6, 'USD'), 'US$524');

  var s = document.getElementById('summary');
  s.textContent = fail ? fail + ' failed, ' + pass + ' passed' : 'All ' + pass + ' tests passed';
  s.className = fail ? 'bad' : 'ok';
  document.title = (fail ? 'FAIL' : 'PASS') + ' — ' + document.title;
})(window.INDIGO);
