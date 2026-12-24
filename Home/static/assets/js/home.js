/* BlackCodeLabs home page: scroll-driven sections, pinned sequences and motion.
 * Structure and timings follow the DOQ home page; the header, footer and cursor belong to the site shell. */
(function () {
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var root = document.querySelector(".dq");
  if (!root) return;

  $("[data-n]").forEach(function (el) { el.textContent = reduce ? el.dataset.n : "0"; });
  var pos = document.getElementById("pos");
  if (pos) pos.innerHTML = pos.textContent.trim().split(/\s+/).map(function (w) { return "<span>" + w + "</span>"; }).join(" ");

  // ---- hero background: light particle field (pauses when the hero is off screen)
  (function () {
    var cvs = document.getElementById("hero-canvas");
    if (!cvs || reduce) return;
    function boot() {
      if (!window.THREE) return;
      var hero = cvs.closest("section"), R = new THREE.WebGLRenderer({ canvas: cvs, antialias: true, alpha: true });
      R.setPixelRatio(Math.min(devicePixelRatio, 2));
      var S = new THREE.Scene(), C = new THREE.PerspectiveCamera(55, 1, .1, 200); C.position.z = 36;
      var N = innerWidth < 700 ? 1200 : 2400, pos = new Float32Array(N * 3), col = new Float32Array(N * 3);
      for (var i = 0; i < N; i++) {
        pos[i * 3] = (Math.random() - .5) * 130; pos[i * 3 + 1] = (Math.random() - .5) * 130; pos[i * 3 + 2] = (Math.random() - .5) * 130;
        var t = Math.random(); col[i * 3] = col[i * 3 + 1] = col[i * 3 + 2] = t > .6 ? .75 : .3;
      }
      var g = new THREE.BufferGeometry();
      g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); g.setAttribute("color", new THREE.BufferAttribute(col, 3));
      S.add(new THREE.Points(g, new THREE.PointsMaterial({ size: .22, vertexColors: true, transparent: true, opacity: .6 })));
      var ico = new THREE.Mesh(new THREE.IcosahedronGeometry(8, 1), new THREE.MeshBasicMaterial({ color: 0xcccccc, wireframe: true, transparent: true, opacity: .42 }));
      S.add(ico);
      var ring = new THREE.Mesh(new THREE.TorusGeometry(13, .35, 8, 70), new THREE.MeshBasicMaterial({ color: 0xcccccc, wireframe: true, transparent: true, opacity: .38 }));
      ring.rotation.x = Math.PI / 2.5; S.add(ring);
      var mx = 0, my = 0, t = 0, live = true;
      function size() { var w = hero.clientWidth, h = hero.clientHeight; R.setSize(w, h, false); C.aspect = w / h; C.updateProjectionMatrix(); }
      size(); addEventListener("resize", size);
      hero.addEventListener("mousemove", function (e) { mx = (e.clientX / innerWidth - .5) * 2; my = (e.clientY / innerHeight - .5) * 2; }, { passive: true });
      new IntersectionObserver(function (en) { live = en[0].isIntersecting; }).observe(hero);
      (function a() { requestAnimationFrame(a); if (!live || document.hidden) return; t += .008;
        ico.rotation.y = t * .2; ico.rotation.x = t * .1; ring.rotation.z = t * .06;
        C.position.x += (mx * 3 - C.position.x) * .022; C.position.y += (-my * 2 - C.position.y) * .022; R.render(S, C); })();
    }
    if (window.THREE) boot(); else addEventListener("load", boot);
  })();

  // ---- contact form -> the same lead endpoint as the pop-up (Telegram alert included)
  var f = document.getElementById("cf"), m = document.getElementById("msg"), t0f = Date.now();
  if (f) f.addEventListener("submit", function (e) {
    e.preventDefault(); m.textContent = "Sending…";
    var needs = $(".tg:checked", f), fd = new FormData(f), body = (fd.get("message") || "").toString().trim();
    var extra = [];
    if (needs.length) extra.push("Needs: " + needs.map(function (x) { return x.dataset.name; }).join(", "));
    if (fd.get("email")) extra.push("Email: " + fd.get("email"));
    fetch(f.dataset.endpoint, { method: "POST", headers: { "Content-Type": "application/json" }, credentials: "same-origin",
      body: JSON.stringify({ niche: "other", service: needs.length ? needs[0].value : "", name: fd.get("name"), phone: fd.get("phone"),
        company: fd.get("company"), goal: (body + (extra.length ? "\n\n" + extra.join("\n") : "")).slice(0, 1500),
        website: fd.get("website"), elapsed: Date.now() - t0f, page: location.pathname }) })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
      .then(function (x) {
        if (x.ok) { f.reset(); $(".tg", f).forEach(function (c) { c.checked = false; }); m.textContent = "Thank you. We will reply shortly."; }
        else { var er = x.j && x.j.errors; m.textContent = er ? Object.keys(er).map(function (k) { return er[k]; }).join(" ") : "Your message was not sent. Try WhatsApp instead."; }
      }).catch(function () { m.textContent = "Your message was not sent. Try WhatsApp instead."; });
  });

  // ---- capabilities switcher
  var cb = $(".capb"), cp = $(".cp");
  cb.forEach(function (b, i) { var on = function () { cb.forEach(function (x, k) { x.classList.toggle("on", k === i); }); cp.forEach(function (x, k) { x.classList.toggle("on", k === i); }); };
    b.onclick = on; b.onmouseenter = on; b.onfocus = on; });
  var capEl = $(".cap")[0], capv = $(".capv")[0];
  cb.forEach(function (b, i) { b.addEventListener("animationend", function (e) { if (e.animationName === "dq-capprog") cb[(i + 1) % cb.length].click(); }); });
  if (capEl) {
    if (reduce) capEl.classList.add("static");
    new IntersectionObserver(function (en) { capEl.classList.toggle("oov", !en[0].isIntersecting); }).observe(capEl);
    capv.addEventListener("mousemove", function (e) { var a = $(".cp.on", capv)[0]; if (!a) return; var r = a.getBoundingClientRect();
      a.style.setProperty("--mx", (e.clientX - r.left) + "px"); a.style.setProperty("--my", (e.clientY - r.top) + "px"); });
  }

  // ---- fanned industries carousel
  var fc = $(".fc"), dots = $(".dots")[0], fe = $(".fan")[0], a = Math.floor(fc.length / 2), lastMove = Date.now();
  function fan() {
    lastMove = Date.now(); var sp = innerWidth < 700 ? 58 : 70, N = fc.length, h = Math.floor(N / 2);
    fc.forEach(function (c, k) {
      var d = ((k - a + h) % N + N) % N - h; if (N % 2 === 0 && d === -h) d = h; var ab = Math.abs(d);
      var jump = c._d !== undefined && Math.abs(d - c._d) > h; if (jump) c.style.transition = "none";
      c.style.transform = "translateX(calc(-50% + " + (d * sp) + "%)) translateY(" + (ab * ab * 12) + "px) rotate(" + (d * 7) + "deg) scale(" + (1 - ab * .07) + ")";
      c.style.zIndex = 10 - ab; c.style.opacity = ab > 2 ? 0 : [1, .8, .5][ab]; c.style.filter = ab ? "blur(" + (ab * 1.6) + "px)" : "none";
      c.style.pointerEvents = ab ? "none" : "auto"; c.classList.toggle("on", !ab); c.setAttribute("aria-hidden", !!ab);
      if (jump) { void c.offsetWidth; c.style.transition = ""; } c._d = d; });
    $("button", dots).forEach(function (d, k) { d.classList.toggle("on", k === a); });
  }
  if (fe && fc.length) {
    fc.forEach(function (_, i) { var d = document.createElement("button"); d.setAttribute("aria-label", "Show industry " + (i + 1)); d.onclick = function () { a = i; fan(); }; dots.append(d); });
    addEventListener("resize", fan);
    var sx = 0; fe.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
    fe.addEventListener("touchend", function (e) { var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 40) { a = (a + (dx < 0 ? 1 : fc.length - 1)) % fc.length; fan(); } });
    $("#prev")[0].onclick = function () { a = (a - 1 + fc.length) % fc.length; fan(); };
    $("#next")[0].onclick = function () { a = (a + 1) % fc.length; fan(); };
    fan();
    if (!reduce) {
      var hold = false, vis = false;
      new IntersectionObserver(function (en) { vis = en[0].isIntersecting; }, { threshold: .35 }).observe(fe);
      [fe, $(".ctrl")[0]].forEach(function (sec) {
        ["mouseenter", "focusin", "touchstart"].forEach(function (ev) { sec.addEventListener(ev, function () { hold = true; }, { passive: true }); });
        ["mouseleave", "focusout"].forEach(function (ev) { sec.addEventListener(ev, function () { hold = false; lastMove = Date.now(); }); });
        sec.addEventListener("touchend", function () { setTimeout(function () { hold = false; lastMove = Date.now(); }, 2500); }, { passive: true }); });
      setInterval(function () { if (!hold && vis && !document.hidden && Date.now() - lastMove > 3000) { a = (a + 1) % fc.length; fan(); } }, 500);
    }
  }

  // ---- stack carousel (circular fan with the active name below)
  (function () {
    var fl = $(".flg"), fnm = $(".fname")[0];
    if (!fl.length || !fnm) return;
    var N = fl.length, h = Math.floor(N / 2), names = fl.map(function (x) { return x.getAttribute("aria-label"); }), roles = fl.map(function (x) { return x.dataset.role || ""; });
    var b = 0, lastF = Date.now(), vis = false;
    function flag() {
      lastF = Date.now(); var sp = innerWidth < 700 ? 66 : 86;
      fl.forEach(function (c, k) {
        var d = ((k - b + h) % N + N) % N - h, ab = Math.abs(d), jump = c._d !== undefined && Math.abs(d - c._d) > h; if (jump) c.style.transition = "none";
        c.style.transform = "translateX(calc(-50% + " + (d * sp) + "px)) scale(" + (1 - ab * .2) + ")"; c.style.opacity = ab > 2 ? 0 : [1, .6, .3][ab];
        c.style.filter = ab ? "blur(" + (ab * 1.2) + "px)" : "none"; c.style.zIndex = 10 - ab; c.classList.toggle("on", !ab);
        if (jump) { void c.offsetWidth; c.style.transition = ""; } c._d = d; });
      fnm.classList.remove("in"); void fnm.offsetWidth; fnm.firstElementChild.textContent = names[b]; fnm.lastElementChild.textContent = roles[b]; fnm.classList.add("in");
    }
    flag(); addEventListener("resize", flag);
    if (!reduce) {
      new IntersectionObserver(function (en) { vis = en[0].isIntersecting; }, { threshold: .3 }).observe($(".flags")[0]);
      setInterval(function () { if (vis && !document.hidden && Date.now() - lastF > 2600) { b = (b + 1) % N; flag(); } }, 400);
    }
  })();

  // ---- FAQ: one open at a time
  $(".faq details").forEach(function (d) { d.addEventListener("toggle", function () { if (d.open) $(".faq details").forEach(function (o) { if (o !== d) o.open = false; }); }); });

  // ---- metric deck (click to cycle; scroll drives it on desktop)
  var mc = $(".mc"), n = mc.length, cur = -1, sd = $(".sdots span");
  function deck(i) { if (i === cur) return; cur = i;
    mc.forEach(function (c, k) { var d = (k - i + n) % n;
      c.style.transform = "translate(" + (d * 38) + "px," + (d * -22) + "px) scale(" + (1 - d * .06) + ") rotate(" + (-5 + d * 4) + "deg)";
      c.style.zIndex = n - d; c.style.opacity = d > 2 ? 0 : 1 - d * .25; c.classList.toggle("on", d === 0); });
    sd.forEach(function (x, k) { x.classList.toggle("on", k === i); }); }
  deck(0); var stackEl = $(".stack")[0]; if (stackEl) stackEl.onclick = function () { deck((cur + 1) % n); };

  // ---- hero build board (sample statuses) and counters
  var S = ["Discovery", "Building", "Testing", "Live"], rows = $(".dl"), t = 0;
  function tick() { rows.forEach(function (r, i) { var k = (t + i) % 4; $(".st", r)[0].textContent = S[k]; r.classList.toggle("done", k === 3); }); }
  tick(); if (!reduce) setInterval(function () { t++; tick(); }, 2600);
  var tot = $(".tot")[0];
  if (tot && !reduce) { var T = +tot.dataset.total || 0, t0 = performance.now() + 1500; tot.textContent = "0";
    (function c(nw) { var p = Math.min(1, Math.max(0, (nw - t0) / 1600)); tot.textContent = Math.round(T * (1 - Math.pow(1 - p, 3))).toLocaleString("en-US"); if (p < 1) requestAnimationFrame(c); })(performance.now()); }
  var rw = $(".rw i");
  if (rw.length && !reduce) { var w = 0; setInterval(function () { var o = rw[w]; w = (w + 1) % rw.length; o.classList.remove("on"); o.classList.add("out"); rw[w].classList.remove("out"); rw[w].classList.add("on");
    setTimeout(function () { o.classList.remove("out"); o.style.transition = "none"; void o.offsetWidth; o.style.transition = ""; }, 900); }, 2800); }
  var tl = $(".tl li"), fill = $(".tl .fill")[0];
  var steps = function (p) { tl.forEach(function (li, i) { li.classList.toggle("on", p >= i / tl.length - .02); }); };
  if (reduce) { steps(1); if (fill) fill.style.transform = "scaleX(1)"; }

  var L = document.getElementById("loader"), coverageLight = $(".cv")[0];
  function ready() { document.documentElement.classList.add("dq-ready"); document.dispatchEvent(new Event("dq:ready")); }
  if (reduce || !window.gsap || !window.ScrollTrigger) { if (L) L.remove(); ready(); return; }

  if (coverageLight) gsap.timeline({ repeat: -1, defaults: { duration: 7, ease: "sine.inOut" } })
    .to(coverageLight, { "--light-x": "78%", "--light-y": "30%" }).to(coverageLight, { "--light-x": "74%", "--light-y": "72%" })
    .to(coverageLight, { "--light-x": "24%", "--light-y": "70%" }).to(coverageLight, { "--light-x": "28%", "--light-y": "28%" }).to(coverageLight, { "--light-x": "50%", "--light-y": "50%" });

  var PIN = innerWidth > 900 && innerHeight >= 560; gsap.registerPlugin(ScrollTrigger); steps(0);
  if (!PIN && fill) gsap.to(fill, { scaleX: 1, ease: "none", scrollTrigger: { trigger: ".tl", start: "top 75%", end: "bottom 55%", scrub: .6, onUpdate: function (s) { steps(s.progress); } } });
  ScrollTrigger.config({ ignoreMobileResize: true });
  var hero = function () {
    gsap.from(".dq .ln>span", { yPercent: 110, duration: 1.1, ease: "power4.out", stagger: .12 });
    gsap.from(".dq .fade", { opacity: 0, y: 20, duration: .9, delay: .5, stagger: .12 });
    ready();
  };
  // splash: the logo mark shows briefly (CSS fades it in), then the screen fades into the page
  var seen = document.documentElement.classList.contains("seen");
  if (seen || !L) { if (L) L.remove(); hero(); }
  else gsap.to(L, { opacity: 0, duration: .45, delay: .7, ease: "power2.inOut", onStart: hero, onComplete: function () { L.remove(); } });

  $(".px").forEach(function (el) { gsap.to(el, { yPercent: +el.dataset.speed, ease: "none", scrollTrigger: { trigger: el.closest("section") || el, start: "top bottom", end: "bottom top", scrub: .7 } }); });
  if (PIN) ["#how", ".value", "#services", "#industry", "#sectors", "#insights", "#partnerships"].forEach(function (q) { var s = $(q)[0]; if (s) $("[data-r]", s).forEach(function (e) { e.removeAttribute("data-r"); }); });
  var R = $("[data-r]"); gsap.set(R, { opacity: 0, y: 44 });
  ScrollTrigger.batch(R, { start: "top 90%", once: true, onEnter: function (b) { gsap.to(b, { opacity: 1, x: 0, y: 0, duration: 1.1, ease: "expo.out", stagger: .1, overwrite: true, clearProps: "transform,opacity" }); } });
  $("[data-n]").forEach(function (el) { var o = { v: 0 }; gsap.to(o, { v: +el.dataset.n, duration: 2, ease: "power2.out", scrollTrigger: { trigger: el, start: "top 88%", once: true }, onUpdate: function () { el.textContent = Math.round(o.v); } }); });
  if (pos) gsap.fromTo("#pos span", { opacity: .15 }, { opacity: 1, stagger: .08, ease: "none", scrollTrigger: { trigger: "#pos", start: "top 75%", end: "bottom 55%", scrub: .7 } });

  // metric deck: cards glide continuously with scroll; the last card holds briefly, then the page moves on
  if (n && $(".deck")[0]) {
    var o = { f: 0 }, I = { v: 0 }, K = .84, clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };
    mc.forEach(function (c) { c.style.transition = "none"; });
    var render = function (f) {
      mc.forEach(function (c, k) {
        var e = k - f, tx, ty, sc, rt, op, z;
        if (e >= 0) { tx = e * 38; ty = e * -22; sc = 1 - e * .06; rt = -5 + e * 4; op = clamp(Math.min(1 - e * .25, 3 - e), 0, 1); z = n - e; }
        else { var g = clamp(-e, 0, 1); tx = -g * Math.min(innerWidth * .55, 560); ty = g * -30; sc = 1; rt = -5 - g * 14; op = 1 - g; z = n + 5; }
        ty += (1 - I.v) * 140; sc *= .85 + .15 * I.v; op *= I.v;
        c.style.transform = "translate(" + tx + "px," + ty + "px) scale(" + sc + ") rotate(" + rt + "deg)"; c.style.opacity = op; c.style.zIndex = Math.round(z * 10);
        c.classList.toggle("on", Math.round(f) === k); });
      sd.forEach(function (x, k) { x.classList.toggle("on", k === Math.round(f)); });
    };
    render(0); gsap.set(".dq .fp", { scale: 0, opacity: 0 });
    var pop = function (v) {
      gsap.to(I, { v: v, duration: v ? .9 : .5, ease: v ? "back.out(1.3)" : "power2.in", overwrite: true, onUpdate: function () { render(o.f); } });
      gsap.to(".dq .fp", { scale: v, opacity: v, duration: v ? .8 : .35, ease: v ? "back.out(1.9)" : "power2.in", stagger: { each: .09, from: v ? "start" : "end" }, overwrite: true });
    };
    ScrollTrigger.create({ trigger: ".deck", start: "top 55%", onEnter: function () { pop(1); }, onLeaveBack: function () { pop(0); } });
    var dtl = gsap.timeline({ scrollTrigger: { trigger: ".deck", start: "top top", end: "bottom bottom", scrub: .5, invalidateOnRefresh: true } })
      .to(o, { f: n - 1, duration: K, ease: "none", onUpdate: function () { render(o.f); } }).to({}, { duration: 1 - K });
    stackEl.onclick = function () { var st = dtl.scrollTrigger, nx = Math.round(o.f) + 1, idx = nx > n - 1 ? 0 : nx, y = st.start + (idx / (n - 1)) * K * (st.end - st.start); scrollTo({ top: y, behavior: "smooth" }); };
  }
  // collabs popup: logo bubbles pop in when the section arrives
  if ($(".deck .fp")[0]) {
    gsap.set(".dq .fp", { scale: 0, opacity: 0 });
    var fpop = function (v) { gsap.to(".dq .fp", { scale: v, opacity: v, duration: v ? .8 : .35, ease: v ? "back.out(1.9)" : "power2.in", stagger: { each: .09, from: v ? "start" : "end" }, overwrite: true }); };
    ScrollTrigger.create({ trigger: ".deck", start: "top 60%", end: "bottom 20%", onEnter: function () { fpop(1); }, onEnterBack: function () { fpop(1); }, onLeaveBack: function () { fpop(0); } });
  }
  gsap.fromTo(".dq .mega", { xPercent: 0 }, { xPercent: -50, duration: 45, ease: "none", repeat: -1 });

  // ===== hero motion and scroll polish =====
  gsap.to(".dq .prog", { scaleX: 1, ease: "none", scrollTrigger: { start: 0, end: "max", scrub: .2 } });
  gsap.to(".dq .hero-in", { y: -70, opacity: .1, ease: "none", scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: .6 } });
  gsap.from(".dq .dispatch .dl", { x: 50, opacity: 0, duration: .9, ease: "power3.out", stagger: .12, delay: seen ? .3 : 1.1 });
  gsap.from(".dq .dsum", { y: 20, opacity: 0, duration: .8, ease: "power3.out", delay: seen ? .85 : 1.65 });
  if (matchMedia("(hover:hover) and (pointer:fine)").matches) {
    var d = $(".dispatch")[0], hh = $(".hero")[0];
    if (d && hh) { var rx = gsap.quickTo(d, "rotationX", { duration: .8, ease: "power3" }), ry = gsap.quickTo(d, "rotationY", { duration: .8, ease: "power3" }); gsap.set(d, { transformPerspective: 900 });
      hh.addEventListener("mousemove", function (e) { var bb = hh.getBoundingClientRect(); ry(((e.clientX - bb.left) / bb.width - .5) * 10); rx(-((e.clientY - bb.top) / bb.height - .5) * 8); });
      hh.addEventListener("mouseleave", function () { rx(0); ry(0); }); }
  }
  if (innerWidth > 900 && !PIN) {
    gsap.fromTo(".dq .c1", { y: 30 }, { y: -50, ease: "none", scrollTrigger: { trigger: ".value", start: "top bottom", end: "bottom top", scrub: 1 } });
    gsap.fromTo(".dq .c2", { y: 34 }, { y: -30, ease: "none", scrollTrigger: { trigger: ".value", start: "top bottom", end: "bottom top", scrub: 1 } });
    gsap.fromTo(".dq .c3", { y: 60 }, { y: -70, ease: "none", scrollTrigger: { trigger: ".value", start: "top bottom", end: "bottom top", scrub: 1 } });
  }
  if (!PIN && fe) gsap.from(".dq .fan", { y: 90, opacity: 0, scale: .92, duration: 1.2, ease: "expo.out", scrollTrigger: { trigger: ".fan", start: "top 88%", once: true } });
  if (!PIN) gsap.fromTo(".dq .band", { clipPath: "inset(10% 6% 10% 6% round 18px)" }, { clipPath: "inset(0% 0% 0% 0% round 18px)", ease: "none", scrollTrigger: { trigger: ".band", start: "top 95%", end: "top 35%", scrub: .6 } });
  var mqa = $(".marq div")[0] && $(".marq div")[0].getAnimations()[0];
  if (mqa) { var mo = { r: 1 }; ScrollTrigger.create({ start: 0, end: "max", onUpdate: function (s) { var v = Math.min(7, 1 + Math.abs(s.getVelocity()) / 350);
    if (v > mo.r) { mo.r = v; mqa.playbackRate = v; } gsap.to(mo, { r: 1, duration: 1.2, ease: "power2.out", overwrite: true, onUpdate: function () { mqa.playbackRate = mo.r; } }); } }); }
  if (!PIN) { gsap.from(".dq .capl-a li", { x: -50, opacity: 0, duration: 1, ease: "expo.out", stagger: .09, scrollTrigger: { trigger: ".capl-a", start: "top 85%", once: true } });
    gsap.from(".dq .capl-b li", { x: 50, opacity: 0, duration: 1, ease: "expo.out", stagger: .09, scrollTrigger: { trigger: ".capl-b", start: "top 85%", once: true } }); }
  if (!PIN) gsap.from(".dq .capv", { x: 70, opacity: 0, duration: 1.2, ease: "expo.out", scrollTrigger: { trigger: ".capv", start: "top 88%", once: true } });
  var cv = $(".cv")[0];
  if (cv && !PIN && innerWidth > 900) gsap.from(".dq .hubc", { x: function (i, el) { return cv.offsetWidth / 2 - (el.offsetLeft + el.offsetWidth / 2); }, y: function (i, el) { return cv.offsetHeight / 2 - (el.offsetTop + el.offsetHeight / 2); },
    scale: .25, opacity: 0, filter: "blur(14px)", ease: "power3.out", stagger: { each: .06, from: "start" }, scrollTrigger: { trigger: cv, start: "top 75%", end: "center center", scrub: .9, invalidateOnRefresh: true } });
  gsap.matchMedia().add("(max-width:900px)", function () { $(".dq .hubc").forEach(function (e) { gsap.from(e, { y: 28, opacity: 0, duration: .6, ease: "power2.out", clearProps: "transform,opacity", scrollTrigger: { trigger: e, start: "top 94%", once: true } }); }); });
  if (cv && !PIN) gsap.from(".dq .cv-mid > *", { y: 36, opacity: 0, duration: 1, clearProps: "transform,opacity", ease: "expo.out", stagger: .1, scrollTrigger: { trigger: cv, start: "top 60%", once: true } });

  // ===== pinned, scroll-driven section sequences (desktop) =====
  gsap.matchMedia().add("(min-width:901px) and (min-height:560px)", function () {
    function seq(sel, dist, build, force) {
      var sec = $(sel)[0]; if (!sec) return; var pin = dist > 0;
      if (pin) { sec.classList.add("pinsec"); if (!force && sec.scrollHeight > innerHeight + 60) { sec.classList.remove("pinsec"); pin = false; } }
      var st = pin ? { trigger: sec, start: "top top", end: function () { return "+=" + Math.round(innerHeight * dist / 100); }, pin: true, scrub: .7, anticipatePin: 1, invalidateOnRefresh: true }
                   : { trigger: sec, start: "top 80%", end: "top 20%", scrub: .7, invalidateOnRefresh: true };
      var tlx = gsap.timeline({ defaults: { ease: "none" }, scrollTrigger: st }); build(tlx); tlx.to({}, { duration: .35 }); return tlx;
    }
    seq(".value", 90, function (t) { t.from(".dq .vc", { y: 170, opacity: 0, stagger: .25, duration: 1 }, 0); });
    seq("#how", 140, function (t) { t.from(".dq .tl li", { y: 60, opacity: 0, stagger: .3, duration: .7 }, 0); t.to(".dq .tl .fill", { scaleX: 1, duration: 2, onUpdate: function () { steps(this.progress()); } }, 0); });
    seq("#services", 120, function (t) { t.from(".dq .capl-a li", { x: -70, opacity: 0, stagger: .12, duration: .7 }, 0); t.from(".dq .capl-b li", { x: 70, opacity: 0, stagger: .12, duration: .7 }, 0); t.from(".dq .capv", { x: 90, opacity: 0, duration: 1 }, .15); });
    seq("#coverage", 170, function (t) { t.from(".dq .hubc", { x: function (i, el) { return cv.offsetWidth / 2 - (el.offsetLeft + el.offsetWidth / 2); }, y: function (i, el) { return cv.offsetHeight / 2 - (el.offsetTop + el.offsetHeight / 2); },
      scale: .25, opacity: 0, filter: "blur(14px)", ease: "power3.out", stagger: .45, duration: 1.1 }, .1); }, true);
    seq("#industry", 130, function (t) {
      t.fromTo(".dq .band", { clipPath: "inset(12% 8% 12% 8% round 18px)", opacity: .2 }, { clipPath: "inset(0% 0% 0% 0% round 18px)", opacity: 1, duration: .8 }, 0);
      t.from("#industry .grid3 .val", { y: 50, opacity: 0, stagger: .15, duration: .5 }, .5); });
    seq("#sectors", 100, function (t) { t.from(".dq .fan", { y: 100, opacity: 0, scale: .9, duration: .9 }, 0); t.from(".dq .ctrl", { y: 30, opacity: 0, duration: .4 }, .6); });
    seq("#partnerships", 0, function (t) { t.from(".dq .pt-row", { x: 90, opacity: 0, stagger: .18, duration: .6 }, 0); });
    seq("#insights", 110, function (t) { t.from(".dq .ins", { y: 110, opacity: 0, rotate: 3, stagger: .2, duration: .7 }, 0); });
    return function () { $(".pinsec").forEach(function (s) { s.classList.remove("pinsec"); }); };
  });
  ScrollTrigger.sort(); if (document.fonts) document.fonts.ready.then(function () { ScrollTrigger.refresh(); }); addEventListener("load", function () { ScrollTrigger.refresh(); });
})();
