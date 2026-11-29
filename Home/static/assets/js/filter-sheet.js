/* Mobile filter sheet: the "Filter" button opens #bf-sheet from the bottom (see shared.css). */
(function () {
  var btn = document.querySelector('.bf-open'), sheet = document.getElementById('bf-sheet');
  if (!btn || !sheet) return;
  var root = document.documentElement, last;
  function isOpen() { return root.classList.contains('bf-open-state'); }
  function open() {
    last = document.activeElement;
    root.classList.add('bf-open-state');
    btn.setAttribute('aria-expanded', 'true');
    sheet.setAttribute('aria-modal', 'true');
    document.body.style.overflow = 'hidden';
    sheet.querySelector('.bf-x').focus();
  }
  function close() {
    root.classList.remove('bf-open-state');
    btn.setAttribute('aria-expanded', 'false');
    sheet.removeAttribute('aria-modal');
    document.body.style.overflow = '';
    if (last) last.focus();
  }
  btn.addEventListener('click', open);
  document.querySelectorAll('[data-bf-close]').forEach(function (e) { e.addEventListener('click', close); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && isOpen()) close(); });
  matchMedia('(min-width:760px)').addEventListener('change', function (m) { if (m.matches && isOpen()) close(); });
})();
