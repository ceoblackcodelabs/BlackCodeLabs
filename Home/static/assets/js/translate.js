/* Footer language changer, powered by Google Website Translator.
   Google's own widget is hidden; our <select> sets the `googtrans` cookie and
   reloads, which is how the widget remembers the language. The Google script is
   only loaded once a visitor picks a language (nothing third-party for English). */
(function () {
  var sel = document.getElementById('lang-select');
  if (!sel) return;
  var host = location.hostname, root = host.split('.').slice(-2).join('.');

  function current() {
    var m = document.cookie.match(/(?:^|; )googtrans=\/[^/]*\/([^;]+)/);
    return m ? decodeURIComponent(m[1]) : '';
  }
  function setCookie(v) {
    var val = v ? '/en/' + v : '';
    var exp = v ? '' : ';expires=Thu, 01 Jan 1970 00:00:00 GMT';
    [null, host, '.' + root].forEach(function (d) {
      document.cookie = 'googtrans=' + val + ';path=/;SameSite=Lax' + exp + (d ? ';domain=' + d : '');
    });
  }
  function load() {
    window.googleTranslateElementInit = function () {
      new google.translate.TranslateElement({ pageLanguage: 'en', autoDisplay: false }, 'google_translate_element');
    };
    var s = document.createElement('script');
    s.src = 'https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit';
    s.async = true;
    document.head.appendChild(s);
  }

  var cur = current();
  if (cur) { sel.value = cur; load(); }
  sel.addEventListener('change', function () {
    setCookie(sel.value);
    location.reload();
  });
})();
