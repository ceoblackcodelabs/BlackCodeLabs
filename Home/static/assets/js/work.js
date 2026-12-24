/* "Our work" viewer: click a project (or wait) to see its full screenshot. */
(function () {
  var root = document.querySelector('.wk'); if (!root) return;
  var tabs = [].slice.call(root.querySelectorAll('.wk-tab')), imgs = [].slice.call(root.querySelectorAll('.wk-frame img'));
  var frame = root.querySelector('.wk-frame'), bar = root.querySelector('.wk-bar'), name = root.querySelector('.wk-caption b');
  var site = root.querySelector('[data-site]'), more = root.querySelector('[data-more]'), cur = 0, timer;
  if (!tabs.length) return;
  function fit(img) {
    if (img.naturalWidth) frame.style.aspectRatio = img.naturalWidth + '/' + img.naturalHeight;
    else img.addEventListener('load', function () { if (img.classList.contains('active')) fit(img); }, { once: true });
  }
  function show(i) {
    cur = i;
    tabs.forEach(function (t, k) { t.classList.toggle('active', k === i); t.setAttribute('aria-selected', k === i); });
    imgs.forEach(function (m, k) { m.classList.toggle('active', k === i); });
    bar.style.width = ((i + 1) / tabs.length * 100) + '%';
    name.textContent = tabs[i].dataset.title; fit(imgs[i]);
    site.href = tabs[i].dataset.url || '#'; site.hidden = !tabs[i].dataset.url;
    more.href = tabs[i].dataset.more;
    var box = tabs[i].parentNode; box.scrollTo({ top: tabs[i].offsetTop - box.clientHeight / 2 + tabs[i].offsetHeight / 2, behavior: 'smooth' });
  }
  function auto() { clearInterval(timer); if (matchMedia('(prefers-reduced-motion: reduce)').matches) return; timer = setInterval(function () { if (!document.hidden) show((cur + 1) % tabs.length); }, 4000); }
  tabs.forEach(function (t, i) { t.addEventListener('click', function () { show(i); auto(); }); });
  show(0); auto();
})();

/* the card row: repeat the cards so the loop never shows a gap, then let CSS slide it */
(function () {
  var reel = document.querySelector('[data-reel]'); if (!reel || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var track = reel.firstElementChild, items = [].slice.call(track.children);
  function copy() { items.forEach(function (c) { var n = c.cloneNode(true); n.setAttribute('aria-hidden', 'true'); n.tabIndex = -1; track.appendChild(n); }); }
  var guard = 0; copy(); while (track.scrollWidth < innerWidth * 2.2 && guard++ < 8) copy();
  // keep the two halves identical: an even number of full sets
  var sets = Math.round(track.children.length / items.length); if (sets % 2) copy();
  reel.style.setProperty('--time', (track.scrollWidth / 2 / 45) + 's'); reel.classList.add('running');
})();
