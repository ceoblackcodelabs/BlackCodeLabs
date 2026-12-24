/* Auto-scrolling client logos: repeat the tiles so the loop has no gap, then let CSS slide them. */
(function () {
  document.querySelectorAll('.cl [data-marquee]').forEach(function (box) {
    var track = box.firstElementChild, items = [].slice.call(track.children);
    if (!items.length || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    function add() { items.forEach(function (el) { var c = el.cloneNode(true); c.setAttribute('aria-hidden', 'true'); c.tabIndex = -1; track.appendChild(c); }); }
    var sets = 1, guard = 0; while (track.scrollWidth < Math.max(screen.width, innerWidth) && guard++ < 12) { add(); sets++; }
    add();
    box.style.setProperty('--time', (track.scrollWidth / 2 / (innerWidth <= 768 ? 35 : 55)) + 's');
    box.classList.add('running');
    box.addEventListener('touchstart', function () { box.classList.add('held'); }, { passive: true });
    ['touchend', 'touchcancel'].forEach(function (e) { box.addEventListener(e, function () { box.classList.remove('held'); }); });
  });
})();
