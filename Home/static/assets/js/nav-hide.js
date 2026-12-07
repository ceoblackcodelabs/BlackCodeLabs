/* Header: hides while scrolling down, comes back as soon as you scroll up or reach the top. */
(function () {
  var nav = document.querySelector('nav');
  if (!nav) return;
  var last = window.pageYOffset || 0, ticking = false, THRESHOLD = 8, REVEAL_AT = 90;
  function drawerOpen() { var d = document.querySelector('.mobile-drawer'); return d && d.classList.contains('open'); }
  function update() {
    ticking = false;
    var y = Math.max(0, window.pageYOffset || 0), dy = y - last;
    if (drawerOpen() || y < REVEAL_AT) { nav.classList.remove('nav-hidden'); last = y; return; }
    if (Math.abs(dy) < THRESHOLD) return;
    nav.classList.toggle('nav-hidden', dy > 0);
    last = y;
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
  // keyboard users tabbing into the header should always see it
  nav.addEventListener('focusin', function () { nav.classList.remove('nav-hidden'); });
})();
