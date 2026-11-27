/* =========================================================
   Chat button + assistant shell.
   ASSISTANT_ENABLED = false (today): the button is a WhatsApp link
   with a message naming the current page.
   ASSISTANT_ENABLED = true (later): opens the chat window and talks
   to API_BASE/assistant/. No AI service is ever called from the browser.
   ========================================================= */
(function (I) {
  'use strict';
  document.addEventListener('DOMContentLoaded', function () {
    var cfg = I.config, fab = document.querySelector('.chat-fab');
    if (!fab) return;
    var ctx = document.body.getAttribute('data-wa-context') || 'your apartments';
    var waText = 'Hello Indigo Luxury Residences, I’d like to ask about ' + ctx + '.';
    fab.href = 'https://wa.me/' + cfg.contact.whatsapp + '?text=' + encodeURIComponent(waText);
    if (!cfg.ASSISTANT_ENABLED || !cfg.API_BASE) return;     // stays a WhatsApp link

    /* ---- future assistant UI ---- */
    var box = document.createElement('section');
    box.className = 'assistant'; box.setAttribute('aria-label', 'Chat with Indigo');
    box.innerHTML = '<header><b>Indigo assistant</b><button type="button" class="btn btn-sm btn-light" data-x aria-label="Close chat">Close</button></header>' +
      '<div class="msgs" aria-live="polite"><div class="msg">Karibu! Ask me about rates, dates, check-in or the area. You can also <a class="link" href="' + fab.href + '" target="_blank" rel="noopener noreferrer">chat with Ruth on WhatsApp</a>.</div></div>' +
      '<form><label class="sr-only" for="as-in">Your message</label><input id="as-in" autocomplete="off" placeholder="Type a message…"/><button class="btn btn-primary btn-sm" type="submit">Send</button></form>';
    document.body.appendChild(box);
    var msgs = box.querySelector('.msgs'), input = box.querySelector('input');
    var history = [];
    function add(text, me) { var d = document.createElement('div'); d.className = 'msg' + (me ? ' me' : ''); d.textContent = text; msgs.appendChild(d); msgs.scrollTop = msgs.scrollHeight; }
    fab.addEventListener('click', function (e) { e.preventDefault(); box.classList.toggle('is-open'); if (box.classList.contains('is-open')) input.focus(); });
    box.querySelector('[data-x]').addEventListener('click', function () { box.classList.remove('is-open'); fab.focus(); });
    box.querySelector('form').addEventListener('submit', function (e) {
      e.preventDefault(); var t = input.value.trim(); if (!t) return; input.value = ''; add(t, true); history.push({ role: 'guest', text: t });
      fetch(cfg.API_BASE.replace(/\/$/, '') + '/assistant/', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ page: location.pathname, messages: history }) })
        .then(function (r) { return r.json(); })
        .then(function (d) { add(d.reply || 'Let me connect you with the team on WhatsApp.'); history.push({ role: 'assistant', text: d.reply }); })
        .catch(function () { add('Sorry, the assistant is unavailable. Please message us on WhatsApp.'); });
    });
  });
})(window.INDIGO = window.INDIGO || {});
