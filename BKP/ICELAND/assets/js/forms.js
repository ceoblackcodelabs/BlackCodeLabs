/* =========================================================
   Currency preference (EUR / ISK) and simple enquiry forms.
   ========================================================= */
(function (T) {
  'use strict';
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* shared currency setting; pages listen for 'tsi:currency' */
  T.currency = function (set) {
    if (set) { try { localStorage.setItem('tsi-cur', set); } catch (e) {} document.dispatchEvent(new CustomEvent('tsi:currency', { detail: set })); return set; }
    var v = 'EUR'; try { v = localStorage.getItem('tsi-cur') || 'EUR'; } catch (e) {}
    return v;
  };

  /* forms with data-form="contact|custom": every field with data-label is sent */
  function initForm(form) {
    var type = form.dataset.form;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.elements.website && form.elements.website.value) return;            // honeypot
      var ok = true, data = {};
      $$('[data-required]', form).forEach(function (i) {
        var bad = !i.value.trim() || (i.type === 'email' && !/^\S+@\S+\.\S+$/.test(i.value)) || (i.type === 'checkbox' && !i.checked);
        var f = i.closest('.field'); if (f) f.classList.toggle('has-error', bad); if (bad) ok = false;
      });
      if (!ok) { T.toast && T.toast('Please complete the highlighted fields.'); var b = form.querySelector('.has-error input,.has-error textarea'); if (b) b.focus(); return; }
      $$('[data-label]', form).forEach(function (i) {
        if (i.type === 'checkbox') { if (i.checked) data[i.dataset.label] = 'Yes'; return; }
        if (i.type === 'radio') { if (i.checked) data[i.dataset.label] = i.value; return; }
        if (i.value.trim()) data[i.dataset.label] = i.value.trim();
      });
      var res = T.api.submitForm(type, data);
      window.open(res.whatsappUrl, '_blank', 'noopener');
      var box = form.parentElement.querySelector('[data-form-success]');
      if (box) {
        box.innerHTML = '<div class="tick"><svg class="icon" aria-hidden="true"><use href="#i-check"/></svg></div><h2 tabindex="-1">Thank you, almost there</h2>' +
          '<p class="muted" style="margin:.5rem 0 1rem">WhatsApp has opened with your message ready. Tap send and Ruth or Kristófer will reply shortly.</p>' +
          '<div class="btn-row"><a class="btn btn-wa" href="' + res.whatsappUrl + '" target="_blank" rel="noopener noreferrer">Open WhatsApp again</a><a class="btn btn-ghost" href="' + res.mailtoUrl + '">Send by email instead</a></div>';
        form.hidden = true; box.hidden = false; var h = box.querySelector('h2'); if (h) h.focus();
      }
    });
    $$('input,textarea,select', form).forEach(function (i) { i.addEventListener('input', function () { var f = i.closest('.field'); if (f) f.classList.remove('has-error'); }); });
  }

  document.addEventListener('DOMContentLoaded', function () { $$('form[data-form]').forEach(initForm); });
})(window.TSI = window.TSI || {});
