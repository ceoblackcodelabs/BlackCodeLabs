/* =========================================================
   One entry point for every form: submitForm(type, data).
   Today: builds a pre-filled WhatsApp message + email fallback,
   and optionally posts to FORM_ENDPOINT.
   Later: posts to API_BASE (see docs/BACKEND_CONTRACT.md) —
   the forms do not need to change.
   ========================================================= */
(function (I) {
  'use strict';
  var TITLES = { booking: 'Booking request', corporate: 'Corporate / long-stay enquiry', contact: 'Website enquiry', review: 'Guest review (please moderate)' };
  var ENDPOINTS = { booking: '/bookings/', corporate: '/enquiries/', contact: '/enquiries/', review: '/reviews/' };

  function lines(type, d) {
    var out = ['*' + (TITLES[type] || 'Website message') + ' — Indigo Luxury Residences*', ''];
    Object.keys(d).forEach(function (k) {
      var v = d[k];
      if (v === '' || v == null || k === 'website') return;   // skip empty + honeypot
      out.push(k + ': ' + v);
    });
    return out.join('\n');
  }

  function submitForm(type, data) {
    var cfg = I.config, text = lines(type, data);
    var res = {
      ok: true,
      text: text,
      whatsappUrl: 'https://wa.me/' + cfg.contact.whatsapp + '?text=' + encodeURIComponent(text),
      mailtoUrl: 'mailto:' + cfg.contact.email + '?subject=' + encodeURIComponent((TITLES[type] || 'Website message') + (data.Name ? ' — ' + data.Name : '')) + '&body=' + encodeURIComponent(text.replace(/\*/g, ''))
    };
    var payload = JSON.stringify({ type: type, data: data, sentAt: new Date().toISOString() });
    // Optional form service (fire and forget, never blocks the guest)
    if (cfg.FORM_ENDPOINT && window.fetch) {
      fetch(cfg.FORM_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: payload }).catch(function () {});
    }
    // Future backend
    if (cfg.API_BASE && window.fetch) {
      res.request = fetch(cfg.API_BASE.replace(/\/$/, '') + (ENDPOINTS[type] || '/enquiries/'), { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: payload })
        .then(function (r) { return r.json(); }).catch(function () { return null; });
    }
    return res;
  }

  I.api = { submitForm: submitForm, buildMessage: lines };
})(window.INDIGO = window.INDIGO || {});
