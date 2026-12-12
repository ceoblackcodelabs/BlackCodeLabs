/* The "8 services. One partner." section on /socials/ — same motion as the home page (assets/js/home.js). */
(function () {
  var cv = document.getElementById("coverage");
  if (!cv || !window.gsap || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var cards = cv.querySelectorAll(".hubc"), nav = document.getElementById("navbar");

  gsap.timeline({ repeat: -1, defaults: { duration: 7, ease: "sine.inOut" } })
    .to(cv, { "--light-x": "78%", "--light-y": "30%" }).to(cv, { "--light-x": "74%", "--light-y": "72%" })
    .to(cv, { "--light-x": "24%", "--light-y": "70%" }).to(cv, { "--light-x": "28%", "--light-y": "28%" })
    .to(cv, { "--light-x": "50%", "--light-y": "50%" });

  var fromCentre = {
    x: function (i, el) { return cv.offsetWidth / 2 - (el.offsetLeft + el.offsetWidth / 2); },
    y: function (i, el) { return cv.offsetHeight / 2 - (el.offsetTop + el.offsetHeight / 2); },
    scale: .25, opacity: 0, filter: "blur(14px)", ease: "power3.out"
  };
  var mm = gsap.matchMedia();
  mm.add("(min-width:901px) and (min-height:560px)", function () {
    cv.classList.add("pinsec");
    var tl = gsap.timeline({ scrollTrigger: {
      trigger: cv, start: "top top", end: function () { return "+=" + Math.round(innerHeight * 1.7); },
      pin: true, scrub: .7, anticipatePin: 1, invalidateOnRefresh: true, refreshPriority: 1,
      onToggle: function (s) { nav.classList.toggle("tucked", s.isActive); }
    } });
    tl.from(cards, Object.assign({ stagger: .45, duration: 1.1 }, fromCentre), .1).to({}, { duration: .35 });
    return function () { cv.classList.remove("pinsec"); nav.classList.remove("tucked"); };
  });
  mm.add("(max-width:900px)", function () {
    cards.forEach(function (e) {
      gsap.from(e, { y: 28, opacity: 0, duration: .6, ease: "power2.out", clearProps: "transform,opacity", scrollTrigger: { trigger: e, start: "top 94%", once: true } });
    });
  });
  addEventListener("load", function () { ScrollTrigger.sort(); ScrollTrigger.refresh(); });
})();
