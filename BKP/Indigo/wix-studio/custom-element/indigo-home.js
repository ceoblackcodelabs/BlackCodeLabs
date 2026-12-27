// Page block for the Wix site: shows the matching Indigo design page inside Wix.
// Custom element tag name: indigo-home
const BASE = 'https://ceoblackcodelabs.github.io/BlackCodeLabs/BKP/Indigo/';
const FONTS = 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Manrope:wght@400;500;600;700;800&display=swap';

// Design page -> Wix page
const ROUTES = [
  ['apartments/oak-classic-residency/', '/oak-classic'],
  ['apartments/neptune-residency/', '/neptune'],
  ['apartments/astoria-residency/', '/astoria'],
  ['apartments/city-oasis-residency/', '/city-oasis'],
  ['apartments/', '/apartments'],
  ['book-now/', '/book'],
  ['reviews/', '/reviews'],
  ['about/', '/about'],
  ['privacy/', '/privacy'],
  ['contact/', '/contact-us'],
  ['guidebooks/oak-classic-residency/', '/guidebooks#guide-oak-classic-residency'],
  ['guidebooks/neptune-residency/', '/guidebooks#guide-neptune-residency'],
  ['guidebooks/astoria-residency/', '/guidebooks#guide-astoria-residency'],
  ['guidebooks/city-oasis-residency/', '/guidebooks#guide-city-oasis-residency'],
  ['guidebooks/', '/guidebooks'],
  ['corporate-long-stays/', '/corporate-stays']
];

// Wix page address -> design page
const PAGES = {
  'apartments': 'apartments/',
  'oak-classic': 'apartments/oak-classic-residency/',
  'neptune': 'apartments/neptune-residency/',
  'astoria': 'apartments/astoria-residency/',
  'city-oasis': 'apartments/city-oasis-residency/',
  'reviews': 'reviews/',
  'about': 'about/',
  'book': 'book-now/',
  'privacy': 'privacy/',
  'accessibility': 'accessibility/',
  'guidebooks': 'guidebooks/',
  'corporate-stays': 'corporate-long-stays/',
  'contact-us': 'contact/'
};

// ?design=about/ previews any design page on the test site
function designPage() {
  const asked = new URLSearchParams(location.search).get('design');
  const known = Object.values(PAGES);
  const path = known.includes(asked) ? asked : PAGES[location.pathname.replace(/^\/|\/$/g, '')];
  return (path || '') + 'index.html';
}

const WHATSAPP = 'https://wa.me/254718998888?text=';

const OTHER_SITES = [
  ['Oak Classic', 'https://airbnb.com/h/oakclassic-kilimani', 'https://www.booking.com/hotel/ke/3br-kilimani-nairobi-oak-classic-china-town-18fl-nairobi.html'],
  ['Neptune', 'https://airbnb.com/h/neptune-lavington', 'https://www.booking.com/hotel/ke/2br-lavington-nairobi-neptune-valley-arcade-16f.html'],
  ['Astoria', 'https://airbnb.com/h/indigo-astoria-2br', 'https://www.booking.com/hotel/ke/2br-lavington-astoria-residency-nairobi-12fl-nairobi.html']
];

const EXTRA_CSS = `
.ix-flow{position:relative;width:100%;max-width:1120px;margin:0 auto 2rem;aspect-ratio:100/37;touch-action:pan-y}
.ix-flow figure{position:absolute;left:50%;top:50%;width:46%;aspect-ratio:4/3;margin:0;border-radius:18px;overflow:hidden;cursor:pointer;background:#e9e5f4;
  box-shadow:0 18px 40px rgba(10,16,60,.22);transform:translate(-50%,-50%) scale(.5);opacity:0;z-index:0;
  transition:transform .8s cubic-bezier(.22,.7,.2,1),opacity .8s,filter .8s,z-index .8s linear}
.ix-flow img{width:100%;height:100%;object-fit:cover;display:block}
.ix-flow figcaption{position:absolute;inset:auto 0 0;padding:2.2rem 1rem .8rem;color:#fff;font-weight:700;text-align:center;
  background:linear-gradient(transparent,rgba(8,10,40,.75));opacity:0;transition:opacity .5s}
.ix-flow [data-pos="0"]{transform:translate(-50%,-50%) scale(1);opacity:1;z-index:5;cursor:default}
.ix-flow [data-pos="0"] figcaption{opacity:1}
.ix-flow [data-pos="1"]{transform:translate(calc(-50% + 44%),-50%) scale(.78);opacity:1;z-index:4;filter:brightness(.78)}
.ix-flow [data-pos="-1"]{transform:translate(calc(-50% - 44%),-50%) scale(.78);opacity:1;z-index:4;filter:brightness(.78)}
.ix-flow [data-pos="2"]{transform:translate(calc(-50% + 78%),-50%) scale(.6);opacity:1;z-index:3;filter:brightness(.6)}
.ix-flow [data-pos="-2"]{transform:translate(calc(-50% - 78%),-50%) scale(.6);opacity:1;z-index:3;filter:brightness(.6)}
@media (max-width:700px){
  .ix-flow{aspect-ratio:100/54;margin-bottom:1.4rem}
  .ix-flow figure{width:68%;border-radius:12px}
  .ix-flow figcaption{font-size:.8rem;padding:1.4rem .5rem .5rem}
  .ix-flow [data-pos="1"]{transform:translate(calc(-50% + 24%),-50%) scale(.8)}
  .ix-flow [data-pos="-1"]{transform:translate(calc(-50% - 24%),-50%) scale(.8)}
  .ix-flow [data-pos="2"]{transform:translate(calc(-50% + 37%),-50%) scale(.62)}
  .ix-flow [data-pos="-2"]{transform:translate(calc(-50% - 37%),-50%) scale(.62)}
}
.ix-lt-actions{display:flex;flex-wrap:wrap;gap:.75rem;justify-content:center;margin-top:1.4rem}
@media (max-width:520px){.ix-lt-actions .btn{width:100%;justify-content:center}}
.ix-lt-cards,.ix-lt-who,.ix-lt-steps{display:grid;gap:1.2rem}
.ix-lt-cards{grid-template-columns:repeat(3,1fr)}
.ix-lt-who,.ix-lt-steps{grid-template-columns:repeat(4,1fr)}
.ix-lt-steps{grid-template-columns:repeat(3,1fr)}
@media (max-width:860px){.ix-lt-cards,.ix-lt-steps{grid-template-columns:1fr}.ix-lt-who{grid-template-columns:repeat(2,1fr)}}
.ix-lt-card,.ix-lt-tile{background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 10px 30px rgba(10,16,60,.08);transition:transform .35s,box-shadow .35s}
.ix-lt-card:hover,.ix-lt-tile:hover{transform:translateY(-6px);box-shadow:0 20px 44px rgba(10,16,60,.16)}
.ix-lt-card img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}
.ix-lt-card div,.ix-lt-tile{padding:1.3rem 1.4rem}
.ix-lt-tile h3,.ix-lt-card h3{margin:0 0 .35rem}
.ix-lt-tile b{display:inline-grid;place-items:center;width:2.4rem;height:2.4rem;border-radius:50%;background:#5b3d99;color:#fff;margin-bottom:.8rem}
.ix-lt-band{text-align:center;color:#fff;border-radius:24px;padding:clamp(2rem,6vw,3.8rem) 1.2rem;background:linear-gradient(135deg,#0a0f3d,#4b2e86)}
.ix-lt-band h2,.ix-lt-band p{color:#fff;margin:0 0 .6rem}
:host{display:block;width:100%;height:auto!important;min-height:0!important}
.ix{font-family:var(--f-sans);font-size:var(--fs-base);line-height:1.7;color:var(--c-text);background:var(--c-ivory);-webkit-font-smoothing:antialiased;overflow:clip;text-align:left}
.ix .reveal,.ix .reveal .eyebrow::before{opacity:1;transform:none}
.ix .site-header{position:sticky;top:0}
.ix .ix-more{display:flex;flex-wrap:wrap;gap:.6rem;justify-content:center;margin-top:1.6rem}
.ix .ix-fab.ix-away{opacity:0;visibility:hidden}
.ix .ix-fab{transition:opacity .3s,visibility .3s;position:fixed;left:14px;bottom:calc(16px + env(safe-area-inset-bottom));z-index:90;display:flex;flex-direction:column;gap:10px}
.ix .ix-fab a{width:54px;height:54px;border-radius:50%;display:grid;place-items:center;color:#fff;border:1px solid rgba(255,255,255,.5);box-shadow:0 6px 18px rgba(7,13,58,.18);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px);opacity:.72;transition:opacity .2s,transform .2s}
.ix .ix-fab a:hover,.ix .ix-fab a:focus-visible{opacity:1;transform:scale(1.06);color:#fff}
.ix .ix-fab .ix-wa{background:rgba(37,211,102,.88)}
.ix .ix-fab .ix-bk{background:rgba(93,62,152,.88);font:700 11px/1.15 var(--f-sans);text-align:center}
.ix .ix-fab svg{width:30px;height:30px;fill:#fff}
.ix .ix-guide-block{scroll-margin-top:90px;padding-block:1.6rem}
.ix .ix-widget{background:var(--c-white);border:1px solid var(--c-line);border-radius:var(--r-lg);box-shadow:var(--sh-2);overflow:hidden}
.ix .ix-widget iframe{display:block;width:100%;height:1100px;border:0}
.ix .ix-widget.ix-short iframe{height:820px}
.ix .ix-loading{padding:3rem 1rem;text-align:center}
.ix .ix-text{max-width:760px}
.ix .ix-text h2{font-size:1.5rem;margin:2rem 0 .6rem}
@media (max-width:680px){.ix .ix-widget iframe,.ix .ix-widget.ix-short iframe{height:78vh;min-height:560px}}
.ix .ix-guide-block h2{margin-bottom:1rem}
.ix .ix-book{align-self:start;position:sticky;top:90px;background:var(--c-white);border:1px solid var(--c-line);border-radius:var(--r-lg);box-shadow:var(--sh-2);padding:1.5rem;display:grid;gap:.7rem}
.ix .ix-book h2{font-size:1.7rem;line-height:1.2}
@media (max-width:900px){.ix .ix-book{position:static;margin-top:2rem}}
@media (max-width:680px){
  .ix .container{padding-inline:1.15rem}
  .ix .section{padding-block:3rem}
  .ix h2{font-size:1.85rem;line-height:1.18}
  .ix .lead{font-size:1rem;line-height:1.6}
  .ix .site-header .btn-header{display:none}
  .ix .hero{min-height:600px;align-items:end}
  .ix .hero picture::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,13,58,.05) 15%,rgba(7,13,58,.6) 48%,rgba(7,13,58,.96) 100%)}
  .ix .hero-inner{padding-block:2rem 1.8rem;text-align:center}
  .ix .hero .tagline{font-size:.64rem;letter-spacing:.2em;white-space:nowrap;margin-bottom:.8rem}
  .ix .hero h1{font-size:2.45rem;line-height:1.08;text-wrap:balance}
  .ix .hero p.lead{font-size:.95rem;margin-top:.8rem}
  .ix .hero-actions{display:grid;gap:.6rem;margin-top:1.3rem}
  .ix .hero-actions .btn{width:100%;justify-content:center}
  .ix .split .float-card{right:.8rem;bottom:.8rem}
  .ix .split-media img{aspect-ratio:4/3;height:auto;object-fit:cover}
  .ix .res-tabs{display:grid;grid-template-columns:1fr 1fr;gap:.5rem;overflow:visible;margin-inline:0;padding:0}
  .ix .res-tab{min-width:0;width:auto;display:block;text-align:center;padding:.75rem .5rem;background:var(--c-white);border:1px solid var(--c-line);border-radius:var(--r-sm)}
  .ix .res-tab .num,.ix .res-tab small{display:none}
  .ix .res-tab b{font-size:1.05rem;line-height:1.2;display:block}
  .ix .res-tab[aria-selected="true"]{background:var(--c-indigo-950);border-color:var(--c-indigo-950)}
  .ix .res-tab[aria-selected="true"] b{color:#fff}
  .ix .res-tab::after{display:none}
  .ix .grid-3{gap:.7rem}
  .ix .grid-3 .feature{display:grid;grid-template-columns:46px 1fr;column-gap:.9rem;align-items:start;padding:1rem;text-align:left}
  .ix .grid-3 .feature .ic{grid-row:span 2;margin:0}
  .ix .grid-3 .feature h3{font-size:1.15rem;margin:0}
  .ix .grid-3 .feature p{font-size:.88rem;margin:.15rem 0 0}
  .ix .cta-band{text-align:center}
  .ix .cta-band .actions{display:grid;gap:.6rem;width:100%}
  .ix .cta-band .btn{justify-content:center;width:100%}
  .ix .ix-more{display:grid;grid-template-columns:1fr 1fr;gap:.5rem}
  .ix .ix-more .btn{justify-content:center;text-align:center;font-size:.76rem;padding-inline:.4rem;white-space:normal;line-height:1.3}
  .ix .f-grid{grid-template-columns:1fr 1fr;gap:1.6rem 1rem}
  .ix .f-grid > :first-child,.ix .f-grid > :last-child{grid-column:1/-1}
  .ix .site-footer h2{font-size:.72rem;letter-spacing:.18em;line-height:1.5}
}
.ix .ix-google-band{background:radial-gradient(circle at 85% 0%,rgba(184,145,63,.3),transparent 45%),linear-gradient(135deg,var(--c-indigo-950),var(--c-indigo-800));color:#fff;text-align:center;padding:3rem 0}
.ix .ix-google-band .g{display:inline-grid;place-items:center;width:58px;height:58px;border-radius:50%;background:#fff;font:800 1.8rem/1 var(--f-sans);color:#4285f4}
.ix .ix-google-band .score{display:flex;justify-content:center;align-items:center;gap:.8rem;margin:.9rem 0 .2rem}
.ix .ix-google-band strong{font:600 3rem/1 var(--f-serif)}
.ix .ix-google-band .stars{color:#f5b942;font-size:1.5rem;letter-spacing:.12em}
.ix .ix-google-band p{color:#cfc8e6;margin:0 0 1.4rem}
.ix .ix-google-band .actions{display:flex;flex-wrap:wrap;gap:.7rem;justify-content:center}
.ix .ix-three{display:flex;flex-wrap:wrap;justify-content:center;gap:1.25rem}
.ix .ix-three > .card{flex:0 0 calc((100% - 2.5rem)/3);min-width:0}
.ix .ix-three .card-media{aspect-ratio:16/11}
.ix .ix-three .card-body{padding:1rem 1.1rem 1.1rem;gap:.45rem}
.ix .ix-three .card-body h3,.ix .ix-three .card-body h2{font-size:1.35rem!important;line-height:1.2}
.ix .ix-three .card-body p,.ix .ix-three .card-body .facts{font-size:.86rem}
.ix .ix-three .chip{font-size:.74rem}
.ix .ix-slider{position:relative;max-width:780px;margin-inline:auto;text-align:center}
.ix .ix-view{overflow:hidden;touch-action:pan-y}
.ix .ix-track{display:flex;align-items:stretch;transition:transform .7s var(--ease)}
.ix .ix-slide{flex:0 0 100%;min-width:0;padding:.5rem .4rem 1.4rem;display:flex}
.ix .ix-slide figure{margin:0;width:100%;display:flex;flex-direction:column;justify-content:center;background:var(--c-white);border:1px solid var(--c-line);border-radius:var(--r-lg);box-shadow:var(--sh-1);padding:2.2rem 2rem}
.ix .ix-slide figure::before{content:'“';font:600 4rem/.8 var(--f-serif);color:var(--c-gold)}
.ix .ix-slide blockquote{margin:0;font:italic 500 1.35rem/1.5 var(--f-serif);color:var(--c-indigo-950)}
.ix .ix-slide figcaption{margin-top:1.1rem;font-weight:700;font-size:.9rem;color:var(--c-purple)}
.ix .ix-dots{display:flex;justify-content:center;gap:2px;flex-wrap:wrap}
.ix .ix-dots button{width:24px;height:24px;border:0;background:none;padding:0;display:grid;place-items:center;cursor:pointer}
.ix .ix-dots button::after{content:'';width:8px;height:8px;border-radius:8px;background:#cfc6e4;transition:width .3s,background .3s}
.ix .ix-dots button[aria-current="true"]::after{width:20px;background:var(--c-purple)}
.ix .ix-actions{display:flex;flex-wrap:wrap;gap:.7rem;justify-content:center;margin-top:1.4rem}
.ix .ix-write{max-width:780px;margin:1.6rem auto 0}
.ix .ix-write[hidden]{display:none}
.ix .ix-contacts{display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
.ix .ix-contact{background:var(--c-white);border:1px solid var(--c-line);border-radius:var(--r-lg);box-shadow:var(--sh-1);padding:1.8rem 1.3rem;text-align:center;display:flex;flex-direction:column;align-items:center;gap:.6rem}
.ix .ix-contact .ic{width:60px;height:60px;border-radius:50%;display:grid;place-items:center;background:var(--c-mist);color:var(--c-purple)}
.ix .ix-contact .ic .icon{width:28px;height:28px}
.ix .ix-contact.wa .ic{background:#e4f8ec;color:#128c4a}
.ix .ix-contact h2{font-size:1.5rem;margin:0}
.ix .ix-contact p{margin:0;font-size:.9rem;color:var(--c-muted);overflow-wrap:anywhere}
.ix .ix-contact .btn{margin-top:auto;justify-content:center;width:100%}
.ix .ix-places{display:grid;grid-template-columns:1fr 1fr;gap:1.25rem;margin-top:1.25rem}
.ix .ix-places .ix-place{background:var(--c-white);border:1px solid var(--c-line);border-radius:var(--r-lg);overflow:hidden}
.ix .ix-places iframe{display:block;width:100%;height:240px;border:0}
.ix .ix-places .ix-place > div:not(.ix-frame){padding:1rem 1.2rem;display:flex;gap:.7rem;align-items:flex-start;justify-content:space-between;flex-wrap:wrap}
.ix .res-chip{background:rgba(255,255,255,.95);color:var(--c-indigo-950);border-color:#fff;font-weight:700;text-shadow:none}
.ix .res-chip .icon,.ix .chip .icon,.ix .map-foot .icon{color:var(--c-purple)}
.ix .map-foot > span:first-child{display:flex;gap:.5rem;align-items:flex-start;font-weight:600}
.ix .powered{flex-basis:100%;text-align:center;border-top:1px solid rgba(255,255,255,.08);padding-top:.9rem}
.ix .f-bottom .powered a{color:var(--c-gold-soft);font-weight:700}
.ix .ix-anim{transition:opacity .6s ease var(--ix-d,0s),transform .6s cubic-bezier(.2,.7,.2,1) var(--ix-d,0s),box-shadow .35s}
.ix .ix-anim:not(.ix-in){opacity:0;transform:translateY(var(--ix-y,26px))}
@media (prefers-reduced-motion:reduce){.ix .ix-anim:not(.ix-in){opacity:1;transform:none}.ix .ix-track{transition:none}}
@media (max-width:960px){.ix .ix-three > .card{flex-basis:calc((100% - 1.25rem)/2)}.ix .ix-contacts,.ix .ix-places{grid-template-columns:1fr}}
@media (max-width:680px){
  .ix .ix-three{gap:.9rem}
  .ix .ix-three > .card{flex-basis:100%}
  .ix .ix-three .card-media{aspect-ratio:16/10}
  .ix .ix-guides > .card{display:grid;grid-template-columns:112px 1fr}
  .ix .ix-guides .card-media{aspect-ratio:auto;height:100%;min-height:132px}
  .ix .ix-guides .card-media picture,.ix .ix-guides .card-media > .placeholder-media{position:absolute;inset:0}
  .ix .ix-guides .placeholder-media{font-size:0}
  .ix .ix-guides .placeholder-media small{display:none}
  .ix .ix-guides .card-body{padding:.85rem .9rem;gap:.3rem}
  .ix .ix-guides .card-body h2{font-size:1.12rem!important}
  .ix .ix-guides .card-body p{font-size:.8rem;line-height:1.45}
  .ix .ix-slide figure{padding:1.6rem 1.15rem}
  .ix .ix-slide blockquote{font-size:1.15rem}
  .ix .ix-actions,.ix .ix-google-band .actions{display:grid}
  .ix .ix-actions .btn,.ix .ix-google-band .btn{justify-content:center}
  .ix .res-chip{left:12px;top:12px;font-size:.8rem}
  .ix .res-stage{min-height:0}
  .ix .res-panel{position:relative;inset:auto}
  .ix .res-panel::after{display:none}
  .ix .res-media{position:relative;inset:auto;height:230px;z-index:0}
  .ix .res-media picture{z-index:0}
  .ix .res-ph{padding-top:3.6rem}
  .ix .res-body{position:static}
  .ix .map-foot{display:grid;gap:.8rem}
  .ix .map-foot > span:last-child{display:grid!important;grid-template-columns:1fr 1fr}
  .ix .map-foot .btn{justify-content:center;text-align:center;white-space:normal}
  .ix .ix-booking .container{width:100%;padding-inline:0}
  .ix .ix-booking{padding-block:0 1.5rem}
  .ix .ix-booking .ix-widget{border:0;border-radius:0;box-shadow:none}
  .ix .ix-booking .ix-widget iframe{height:96vh}
  .ix .ix-booking-hero{padding-block:1.6rem 1.2rem;text-align:center}
  .ix .ix-booking-hero h1{font-size:1.9rem}
  .ix .ix-booking-hero .lead{font-size:.9rem}
}
.ix.ix-bookpage .ix-booking-hero{padding-block:1.8rem 1.4rem}
.ix.ix-bookpage .ix-booking-hero h1{font-size:clamp(1.8rem,3.2vw,2.6rem)}
.ix .ix-sr{position:absolute;width:1px;height:1px;margin:0;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.ix.ix-bookpage .ix-booking{padding-block:1.5rem 2.5rem}
.ix.ix-bookpage .ix-booking .container{width:100%;max-width:1320px;margin-inline:auto}
.ix.ix-bookpage .ix-booking .ix-widget{background:#fff;border:0;border-radius:var(--r-lg);box-shadow:none;overflow:visible;padding:16px 16px 0}
@media (max-width:991px){
  .ix.ix-bookpage .site-header{position:static}
  .ix.ix-bookpage .ix-booking{padding-block:.75rem 1.5rem}
  .ix.ix-bookpage .ix-booking .container{padding-inline:0}
  .ix.ix-bookpage .ix-booking .ix-widget{padding:0;border-radius:0}
}
.ix .ix-widget.ix-write iframe{height:125px;min-height:0}
.ix .ix-widget.ix-write.ix-open iframe{height:560px}
.ix .ix-write-hint{margin:1.2rem 0 -.8rem;text-align:center;font-size:.9rem;color:var(--c-muted)}
.ix .ix-write-hint[hidden],.ix .ix-actions .btn[hidden]{display:none}
/* Frames are scaled with transform, not zoom: iPhone browsers shrink zoomed frames twice */
.ix .ix-frame{overflow:hidden;width:100%;height:calc(var(--h) * var(--z));--h:320px}
.ix .ix-frame > iframe{display:block;width:calc(100% / var(--z))!important;height:var(--h)!important;min-height:0!important;max-width:none;border:0;transform:scale(var(--z));transform-origin:0 0}
.ix .ix-places .ix-frame{--h:240px}
.ix .map-frame .ix-frame{--h:300px}
.ix .ix-widget .ix-frame{--h:760px}
.ix .ix-booking .ix-widget .ix-frame{--h:calc(76vh / var(--z))}
.ix .ix-write .ix-frame{--h:125px}
.ix .ix-write.ix-open .ix-frame{--h:560px}
@media (max-width:680px){
  .ix .container{width:100%;padding-inline:.7rem}
  .ix .ix-booking .container{padding-inline:0}
  .ix .res-body{padding:1.1rem .95rem}
  .ix .res-panel{border-radius:18px}
  .ix .res-facts span{padding:.3rem .65rem}
  .ix .res-actions{display:grid;grid-template-columns:1fr 1fr;width:100%}
  .ix .res-actions .btn{justify-content:center;padding-inline:.5rem}
  .ix .grid-2 .feature{display:grid;grid-template-columns:46px 1fr;column-gap:.9rem;align-items:start;padding:1rem;text-align:left}
  .ix .grid-2 .feature .ic{grid-row:span 2;margin:0}
  .ix .grid-2 .feature h3{font-size:1.15rem;margin:0}
  .ix .grid-2 .feature p{font-size:.88rem;margin:.15rem 0 0}
  .ix .grid-2{gap:.7rem}
  .ix .cta-band{padding-inline:1rem}
}
`;

const REVIEWS_URL = 'https://www.google.com/maps/search/?api=1&query=Indigo%20Luxury%20Residences%20Nairobi';
const WA_ICON = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3C8.8 3 3 8.7 3 15.8c0 2.3.6 4.5 1.8 6.4L3 29l7-1.8c1.8 1 3.9 1.5 6 1.5 7.2 0 13-5.7 13-12.9S23.2 3 16 3zm0 23.5c-1.9 0-3.8-.5-5.4-1.5l-.4-.2-4.1 1.1 1.1-4-.3-.4a10.5 10.5 0 0 1-1.7-5.7C5.2 10 10 5.2 16 5.2s10.8 4.8 10.8 10.6S22 26.500 16 26.500zm5.9-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2l-1 1.200c-.2.200-.4.200-.7.100-.3-.200-1.400-.500-2.600-1.600-1-.900-1.600-1.900-1.800-2.200-.2-.300 0-.500.1-.600l.5-.600.3-.500c.1-.200.1-.4 0-.600l-1-2.400c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.400-.3.3-1.200 1.100-1.200 2.800s1.2 3.200 1.400 3.500c.2.200 2.4 3.700 5.9 5.100 2.900 1.200 3.500.9 4.100.9.600-.1 1.900-.8 2.200-1.600.3-.8.3-1.400.2-1.600-.1-.1-.3-.2-.6-.4z"/></svg>';

const floating = () => el('<div class="ix-fab">'
  + '<a class="ix-bk" href="/book" target="_top" aria-label="Book now">Book<br>now</a>'
  + '<a class="ix-wa" target="_blank" rel="noopener noreferrer" aria-label="Chat on WhatsApp" href="' + WHATSAPP + encodeURIComponent('Hello Indigo, I’d like to book a stay.') + '">' + WA_ICON + '</a></div>');

const googleReviews = () => el('<section class="ix-google-band" id="google-reviews"><div class="container"><span class="g">G</span>'
  + '<div class="score"><strong>5.0</strong><span class="stars" aria-label="5 out of 5">★★★★★</span></div><p>From 7 reviews on Google</p>'
  + '<div class="actions"><a class="btn btn-gold" target="_blank" rel="noopener noreferrer" href="' + REVIEWS_URL + '">Read our Google reviews</a>'
  + '<a class="btn btn-light" target="_blank" rel="noopener noreferrer" href="' + REVIEWS_URL + '">Leave a review</a></div></div></section>');

// Guest words as shown in the review app on the site
const GUEST_REVIEWS = [
  ['Nina Zynches, Poland', 'What a lovely place! The interior design is beautiful and the bed is super comfortable. Communication with Ruth and Esther were excellent.'],
  ['Kristofer A., Iceland', 'Beautiful apartment with everything you need. I especially loved the quiet environment and the modern furnishings. Highly recommended for anyone visiting Nairobi!'],
  ['Lamprose, Greece', 'My business trip was very smooth thanks to Indigo Luxury Residences. The apartment was spotless, comfortable, and perfectly located. Check-in was easy, and communication was excellent.'],
  ['Samuel M.', 'I loved the calm environment and the premium finishing. This is a true luxury stay. Highly recommended for business or leisure.'],
  ['George C., USA', 'Amazing apartment, quiet neighborhood, and extremely professional service. I couldn’t have asked for a better experience.'],
  ['Elena R., Spain', 'Fantastic stay! The apartment felt luxurious and very clean. The bed was incredibly comfortable and the location is perfect. Customer service was top-notch. I will recommend Indigo Luxury Residences to my friends.'],
  ['Aisha M., Kenya', 'This is the best serviced apartment I have ever stayed in Nairobi. Stylish, secure, and very quiet. Ruth ensured I had everything I needed for a relaxing stay. Worth every coin.'],
  ['Daniel K., USA', 'Clean, modern, and peaceful. Communication with Ruth was fast and professional. I highly recommend Indigo Luxury Residences for anyone visiting Nairobi.'],
  ['Marie L., France', 'My stay at Indigo Luxury Residences was exceptional. The apartment was spotless, beautiful, and extremely comfortable. The attention to detail made me feel at home.'],
  ['Trevis Ryan, Kenya', 'My stay at Indigo Luxury Residences was excellent from start to finish. The apartment was spotless, beautifully furnished, and extremely comfortable. The communication was fast and professional, and check-in was very smooth. I especially loved the peaceful environment and the attention to detail in every room. I would definitely return and highly recommend Indigo Luxury Residences to anyone looking for a premium stay in Nairobi.']
];

const slider = () => el('<div class="ix-slider" aria-roledescription="carousel" aria-label="Guest reviews"><div class="ix-view"><div class="ix-track">'
  + GUEST_REVIEWS.map(([name, words]) => '<div class="ix-slide"><figure><blockquote>' + words + '</blockquote><figcaption>' + name + '</figcaption></figure></div>').join('')
  + '</div></div><div class="ix-dots">'
  + GUEST_REVIEWS.map((r, i) => '<button type="button" aria-label="Review ' + (i + 1) + '"></button>').join('') + '</div></div>');

const contactCard = (cls, icon, title, text, label, href) => '<div class="ix-contact ' + cls + '"><span class="ic"><svg class="icon" aria-hidden="true"><use href="#i-' + icon + '"/></svg></span>'
  + '<h2>' + title + '</h2><p>' + text + '</p><a class="btn ' + (cls === 'wa' ? 'btn-wa' : 'btn-dark') + '" href="' + href + '"' + (cls === 'wa' ? ' target="_blank" rel="noopener noreferrer"' : '') + '>' + label + '</a></div>';

const place = (name, address, query) => '<div class="ix-place"><iframe title="Map of ' + name + '" loading="lazy" src="https://www.google.com/maps?q=' + encodeURIComponent(query) + '&output=embed"></iframe>'
  + '<div><span><b>' + name + '</b><br>' + address + '</span><a class="btn btn-ghost btn-sm" target="_blank" rel="noopener noreferrer" href="https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(query) + '">Directions</a></div></div>';

const contactSection = () => el('<section class="section-tight"><div class="container"><div class="ix-contacts">'
  + contactCard('wa', 'wa', 'WhatsApp', 'The quickest way to reach Ruth and the team.', 'Chat on WhatsApp', WHATSAPP + encodeURIComponent('Hello Indigo, I have a question.'))
  + contactCard('', 'phone', 'Call us', '+254 718 998 888<br>+254 738 998 888', 'Call now', 'tel:+254718998888')
  + contactCard('', 'mail', 'Email', 'info@indigoluxuryresidence.com', 'Send an email', 'mailto:info@indigoluxuryresidence.com')
  + '</div><div class="ix-places">'
  + place('Kilimani', 'George Padmore Road, Nairobi', 'George Padmore Road, Kilimani, Nairobi')
  + place('Lavington', 'Mararo Road, near Valley Arcade', 'Valley Arcade, Mararo Road, Lavington, Nairobi')
  + '</div></div></section>');

// The booking widget and review app stay on their own Wix pages; this reads them from there.
function fromPage(path, pick) {
  return new Promise((resolve) => {
    const frame = document.createElement('iframe');
    frame.setAttribute('aria-hidden', 'true');
    frame.tabIndex = -1;
    frame.style.cssText = 'position:fixed;left:-9999px;top:0;height:900px;border:0;width:' + Math.max(window.innerWidth, 360) + 'px';
    frame.src = path + (location.search.includes('rc=test-site') ? '?rc=test-site' : '');
    document.body.appendChild(frame);
    let tries = 0;
    const timer = setInterval(() => {
      let found = '';
      try { found = pick(frame.contentDocument) || ''; } catch (e) { /* still loading */ }
      if (found || (tries += 1) > 60) {
        clearInterval(timer);
        frame.remove();
        resolve(found);
      }
    }, 300);
  });
}

const frameSrc = (selector) => (doc) => {
  const frame = doc.querySelector(selector);
  return frame && /^https:/.test(frame.src) ? frame.src : '';
};

const widgetBox = (title) => el('<div class="ix-widget"><p class="ix-loading">Loading ' + title + '…</p></div>');

// On phones the page is zoomed; take each frame out of that zoom and scale it instead
function fitFrame(frame) {
  const page = frame.getRootNode().querySelector('.ix');
  const zoom = page && parseFloat(page.style.zoom);
  if (!zoom || frame.parentElement.classList.contains('ix-frame')) return;
  const wrap = Object.assign(document.createElement('div'), { className: 'ix-frame' });
  wrap.style.zoom = String(1 / zoom);
  wrap.style.setProperty('--z', String(zoom));
  frame.replaceWith(wrap);
  wrap.appendChild(frame);
}

function showWidget(box, title, src, fallback) {
  if (!box) return;
  box.innerHTML = '';
  if (!src) {
    box.appendChild(el('<p class="ix-loading"><a class="btn btn-primary" href="' + fallback + '" target="_top">Open ' + title + '</a></p>'));
    return;
  }
  const frame = Object.assign(document.createElement('iframe'), { src, title });
  box.appendChild(frame);
  fitFrame(frame);
}

const hero = (eyebrow, title, lead) => '<section class="page-hero"><div class="container"><p class="eyebrow">' + eyebrow + '</p><h1>' + title + '</h1><p class="lead">' + lead + '</p></div></section>';

const get = async (path) => {
  const res = await fetch(BASE + path);
  if (!res.ok) throw new Error(path + ' ' + res.status);
  return res.text();
};
const parse = (html) => new DOMParser().parseFromString(html, 'text/html');

function mapLink(href, page) {
  if (!href || /^(#|\/|https?:|mailto:|tel:)/.test(href)) return href;
  const path = new URL(href, BASE + page).href.slice(BASE.length).split(/[?#]/)[0].replace(/index\.html$/, '');
  if (path === '') return '/';
  const hit = ROUTES.find(([from]) => path.startsWith(from));
  return hit ? hit[1] : '/';
}

function fixAssets(root, page) {
  const abs = (u) => new URL(u, BASE + page).href;
  root.querySelectorAll('[data-full]').forEach((el) => el.setAttribute('data-full', abs(el.getAttribute('data-full'))));
  root.querySelectorAll('img[src]').forEach((el) => el.setAttribute('src', abs(el.getAttribute('src'))));
  root.querySelectorAll('[data-swap]').forEach((el) => el.setAttribute('data-swap', abs(el.getAttribute('data-swap'))));
  root.querySelectorAll('source[srcset]').forEach((el) => el.setAttribute('srcset',
    el.getAttribute('srcset').split(',').map((part) => {
      const [u, w] = part.trim().split(/\s+/);
      return abs(u) + (w ? ' ' + w : '');
    }).join(', ')));
  root.querySelectorAll('a[href]').forEach((a) => {
    const href = mapLink(a.getAttribute('href'), page);
    a.setAttribute('href', href);
    if (href.startsWith('/')) a.setAttribute('target', '_top');
  });
}

const el = (html) => {
  const t = document.createElement('template');
  t.innerHTML = html.trim();
  return t.content.firstElementChild;
};

// Prices come from the booking system, so the pages show none of their own.
function removePrices(doc) {
  doc.querySelectorAll('.quick, .tp, .res-price, .skip-link, .toast, .chat-fab, .back-top, .mobile-book, form.filters, script').forEach((n) => n.remove());
  doc.querySelectorAll('.section.bg-indigo, .section-tight.bg-indigo').forEach((n) => n.remove());
  doc.querySelectorAll('.rates').forEach((n) => (n.closest('section') || n).remove());
  doc.querySelectorAll('.price-line').forEach((n) => { if (!/From KES /.test(n.textContent)) n.innerHTML = '<span class="link">View apartment</span>'; });
  doc.querySelectorAll('.acc-item').forEach((n) => { if (/KES|discount|deposit|M-Pesa/i.test(n.textContent)) n.remove(); });
  const text = (sel, value) => doc.querySelectorAll(sel).forEach((n) => { n.textContent = value; });
  text('.hero p.lead', 'Beautifully furnished homes in Nairobi for short stays, long stays and business trips. Check availability and book directly with us.');
  text('.cta-band p', 'Check live availability, or message us on WhatsApp. Ruth and the team reply quickly.');
  doc.querySelectorAll('.page-hero p').forEach((n) => { n.textContent = n.textContent.replace(' Filter by area, bedrooms and guests.', ' Choose one to take a closer look.'); });
  doc.querySelectorAll('a[href]').forEach((a) => {
    if (a.textContent.trim() === 'Check prices & book') a.textContent = 'Check availability';
  });
}

// Booking stays on the existing Book Now page, so design forms are swapped for links.
function replaceForms(doc) {
  const panel = doc.querySelector('.booking-panel');
  if (panel) {
    const name = (doc.querySelector('h1') || {}).textContent || 'your apartment';
    const others = panel.querySelector('.alt-links');
    panel.replaceWith(el('<aside class="ix-book" id="booking"><h2>Book your stay</h2>'
      + '<p class="muted">See live availability, or send us your dates on WhatsApp.</p>'
      + '<a class="btn btn-primary btn-block" href="/book" target="_top">Check availability</a>'
      + '<a class="btn btn-wa btn-block" target="_blank" rel="noopener noreferrer" href="' + WHATSAPP + encodeURIComponent('Hello Indigo, I’d like to book ' + name + '.') + '">WhatsApp us</a>'
      + (others ? others.outerHTML : '') + '</aside>'));
  }
  doc.querySelectorAll('main form').forEach((form) => {
    const section = form.closest('section') || form;
    if (!section.isConnected) return;
    const review = /review/i.test(section.textContent);
    const anchor = section.id || (section.querySelector('[id="write"]') || {}).id || '';
    const subject = review ? 'I’d like to leave a review.' : 'I have a question.';
    section.replaceWith(el('<section class="section-tight"' + (anchor ? ' id="' + anchor + '"' : '') + '><div class="container"><div class="cta-band"><div><h2>' + (review ? 'Share your stay' : 'Talk to us') + '</h2>'
      + '<p>' + (review ? 'Tell us about your visit. Your words help future guests.' : 'Send a message and Ruth and the team will reply.') + '</p></div><div class="actions">'
      + '<a class="btn btn-gold" target="_blank" rel="noopener noreferrer" href="' + WHATSAPP + encodeURIComponent('Hello Indigo, ' + subject) + '">WhatsApp us</a>'
      + (review ? '' : '<a class="btn btn-light" href="tel:+254718998888">Call us</a>')
      + '<a class="btn btn-light" href="mailto:info@indigoluxuryresidence.com">Email us</a></div></div></div></section>'));
  });
}

async function addGuides(doc) {
  const names = ['oak-classic-residency', 'neptune-residency', 'astoria-residency', 'city-oasis-residency'];
  const blocks = await Promise.all(names.map(async (slug) => {
    const page = 'guidebooks/' + slug + '/index.html';
    const source = parse(await get(page));
    const body = source.querySelector('.guide-grid') || source.querySelector('.notice');
    if (!body) return '';
    fixAssets(body, page);
    const title = slug.split('-').map((w) => w[0].toUpperCase() + w.slice(1)).join(' ');
    return '<div class="ix-guide-block" id="guide-' + slug + '"><h2>' + title + ' guide</h2>' + body.outerHTML + '</div>';
  }));
  doc.querySelector('main').appendChild(el('<section class="section-tight"><div class="container">' + blocks.join('') + '</div></section>'));
}

// Five photos in a row: the middle one is in focus and they move round to the right.
function startFlows(root) {
  root.querySelectorAll('.ix-flow').forEach((flow) => {
    const items = [...flow.querySelectorAll('figure')];
    const n = items.length;
    let current = 0;
    let startX = null;
    const paint = () => items.forEach((item, i) => {
      let pos = (i - current + n) % n;
      if (pos > n / 2) pos -= n;
      item.dataset.pos = pos;
    });
    // Lowering the index moves every photo one place to the right
    const go = (to) => { current = (to + n) % n; paint(); };
    let timer;
    const play = () => {
      clearInterval(timer);
      timer = setInterval(() => { if (!document.hidden) go(current - 1); }, 3000);
    };
    items.forEach((item, i) => item.addEventListener('click', () => { go(i); play(); }));
    flow.addEventListener('pointerdown', (e) => { startX = e.clientX; });
    flow.addEventListener('pointerup', (e) => {
      if (startX !== null && Math.abs(e.clientX - startX) > 40) { go(current + (e.clientX < startX ? 1 : -1)); play(); }
      startX = null;
    });
    paint();
    play();
  });
}

class IndigoHome extends HTMLElement {
  connectedCallback() {
    if (this.shadowRoot) return;
    this.attachShadow({ mode: 'open' });
    this.render().catch((err) => {
      console.error(err);
      this.shadowRoot.innerHTML = '<p style="font:16px sans-serif;padding:2rem;text-align:center">'
        + '<a href="/book" target="_top">Check availability and book</a> or call +254 718 998 888</p>';
    });
  }

  async render() {
    if (!document.querySelector('link[data-indigo-fonts]')) {
      const font = Object.assign(document.createElement('link'), { rel: 'stylesheet', href: FONTS });
      font.setAttribute('data-indigo-fonts', '');
      document.head.appendChild(font);
    }
    const page = designPage();
    const base = { 'book-now/index.html': 'index.html', 'accessibility/index.html': 'privacy/index.html' }[page] || page;
    if (!document.querySelector('style[data-indigo]')) {
      // The floating Google badge is replaced by a reviews section on the page
      const style = Object.assign(document.createElement('style'), { textContent: 'mkp-google-reviews,#BACK_TO_TOP_BUTTON{display:none!important}'
        + 'div:has(> wix-default-custom-element),div:has(> indigo-home){margin-bottom:0!important}' });
      style.setAttribute('data-indigo', '');
      document.head.appendChild(style);
    }
    const [html, ...sheets] = await Promise.all(
      [base, 'assets/css/tokens.css', 'assets/css/base.css', 'assets/css/components.css', 'assets/css/pages.css'].map(get));
    const css = sheets.join('\n')
      .replace(/:root/g, ':host')
      .replace(/(^|[}\s,])body(?=[\s{.,:])/g, '$1.ix')
      .replace(/url\((['"]?)\.\.\//g, 'url($1' + BASE + 'assets/');

    const doc = parse(html);
    removePrices(doc);
    replaceForms(doc);
    fixAssets(doc.body, base);
    if (page === 'guidebooks/index.html') {
      doc.querySelectorAll('a.card[href*="#guide-"]').forEach((a) => {
        a.setAttribute('href', '#' + a.getAttribute('href').split('#')[1]);
        a.removeAttribute('target');
      });
      await addGuides(doc);
    }

    const footer = doc.querySelector('.site-footer');
    if (footer) footer.id = 'contact';
    doc.querySelectorAll('.f-links a').forEach((a) => { if (/House rules/.test(a.textContent)) a.parentElement.remove(); });
    doc.querySelectorAll('.f-bottom a').forEach((a) => { if (a.textContent === 'Terms') a.remove(); });

    const cta = doc.querySelector('.cta-band');
    if (cta) {
      cta.insertAdjacentHTML('afterend', '<div class="ix-more">' + OTHER_SITES.map(([name, airbnb, booking]) =>
        `<a class="btn btn-ghost btn-sm" href="${airbnb}" target="_blank" rel="noopener noreferrer">${name} on Airbnb</a>`
        + (booking ? `<a class="btn btn-ghost btn-sm" href="${booking}" target="_blank" rel="noopener noreferrer">${name} on Booking.com</a>` : '')).join('') + '</div>');
    }

    const main = doc.querySelector('main');
    if (page === 'book-now/index.html') {
      // No banner here; the heading is kept for search engines and screen readers only
      main.innerHTML = '<h1 class="ix-sr">Check availability and book</h1>';
      const section = el('<section class="section-tight ix-booking"><div class="container"></div></section>');
      const box = widgetBox('booking');
      section.firstElementChild.appendChild(box);
      main.appendChild(section);
    }
    if (page === 'reviews/index.html') {
      const section = el('<section class="section-tight"><div class="container"></div></section>');
      const wrap = section.firstElementChild;
      wrap.appendChild(slider());
      wrap.appendChild(el('<div class="ix-actions"><button type="button" class="btn btn-primary" data-write>Write a review</button></div>'));
      const box = widgetBox('the review form');
      box.classList.add('ix-short', 'ix-write');
      box.id = 'write';
      box.hidden = true;
      wrap.appendChild(el('<p class="ix-write-hint" hidden>Tap “Leave a Review” below to open the form.</p>'));
      wrap.appendChild(box);
      main.querySelectorAll(':scope > section:not(.page-hero)').forEach((n) => n.remove());
      main.appendChild(section);
    }
    if (page === 'index.html') {
      const quote = doc.querySelector('.testimonial');
      if (quote) {
        quote.className = 'ix-home-reviews';
        quote.innerHTML = '<div class="section-head center"><p class="eyebrow">Wall of love</p><h2>What our guests say</h2></div>';
        quote.appendChild(slider());
        quote.appendChild(el('<div class="ix-actions"><a class="btn btn-ghost" href="/reviews" target="_top">All reviews</a></div>'));
      }
    }
    if (page === 'contact/index.html') {
      main.querySelectorAll(':scope > section:not(.page-hero)').forEach((n) => n.remove());
      main.appendChild(contactSection());
    }
    if (page === 'apartments/index.html' || page === 'guidebooks/index.html') {
      const grid = main.querySelector('.grid.grid-2');
      if (grid) grid.className = 'ix-three' + (page === 'guidebooks/index.html' ? ' ix-guides' : '');
    }
    if (page === 'accessibility/index.html') {
      main.innerHTML = hero('Our commitment', 'Accessibility statement', 'How we work to make this website usable by everyone.')
        + '<section class="section-tight"><div class="container ix-text"><p class="ix-loading">Loading…</p></div></section>';
    }
    if (main && (page === 'index.html' || /^(apartments|about|reviews)\//.test(page))) main.appendChild(googleReviews());
    doc.querySelectorAll('.f-bottom a').forEach((a) => {
      if (a.textContent === 'Privacy') a.insertAdjacentHTML('beforebegin', '<a href="/accessibility" target="_top">Accessibility</a>');
    });
    const bottom = doc.querySelector('.f-bottom');
    if (bottom) bottom.appendChild(el('<span class="powered">Powered by <a href="https://blackcodelab.com" target="_blank" rel="noopener">BlackCodeLabs</a></span>'));
    if (page !== 'book-now/index.html') doc.body.appendChild(floating());
    // Keep visitors on the test site while testing
    if (location.search.includes('rc=test-site')) {
      doc.querySelectorAll('a[href^="/"]').forEach((a) => {
        const [path, hash] = a.getAttribute('href').split('#');
        a.setAttribute('href', path + '?rc=test-site' + (hash ? '#' + hash : ''));
      });
    }

    this.shadowRoot.innerHTML = '<style>' + css + EXTRA_CSS + '</style><div class="ix">' + doc.body.innerHTML + '</div>';
    // Wix forces phones to a 320px page; scale back to the phone's real width.
    if (document.getElementById('wixMobileViewport') && document.documentElement.clientWidth <= 340) {
      const width = Math.min(Math.max(window.screen.width, 360), 430);
      this.shadowRoot.querySelector('.ix').style.zoom = String(320 / width);
    }
    if (page === 'book-now/index.html') this.shadowRoot.querySelector('.ix').classList.add('ix-bookpage');
    this.shadowRoot.querySelectorAll('iframe').forEach(fitFrame);
    this.wire(this.shadowRoot);
    startFlows(this.shadowRoot);
    this.slide(this.shadowRoot);
    this.animate(this.shadowRoot);
    // The round buttons step aside so they never cover the footer links
    const bottomBar = this.shadowRoot.querySelector('.f-bottom');
    const fab = this.shadowRoot.querySelector('.ix-fab');
    if (bottomBar && fab) new IntersectionObserver(([entry]) => fab.classList.toggle('ix-away', entry.isIntersecting)).observe(bottomBar);
    this.fill(page);
    // Links such as /#guidebooks arrive before the page is drawn
    const anchor = location.hash.slice(1) && this.shadowRoot.getElementById(location.hash.slice(1));
    if (anchor) setTimeout(() => anchor.scrollIntoView(), 500);
  }

  async fill(page) {
    const root = this.shadowRoot;
    if (page === 'book-now/index.html') {
      showWidget(root.querySelector('.ix-widget'), 'booking', await fromPage('/book-now', frameSrc('iframe[src*="filesusr"]')), '/book-now');
      // The booking screens grow to their full height and scroll with the page
      const frame = root.querySelector('.ix-widget iframe');
      if (frame) this.fitBooking(frame);
      // Always give guests another way to book if the online screens are slow
      const holder = root.querySelector('.ix-booking .container');
      if (holder) holder.appendChild(el('<p class="ix-help" style="text-align:center;margin:1.2rem 1rem 0;font-size:.95rem;line-height:1.6">Having trouble booking online? Message us on <a href="https://wa.me/254718998888?text=Hello%20Indigo%2C%20I%27d%20like%20to%20book%20a%20stay." target="_blank" rel="noopener noreferrer"><b>WhatsApp +254 718 998 888</b></a>, call <a href="tel:+254718998888"><b>+254 718 998 888</b></a> or email <a href="mailto:info@indigoluxuryresidence.com"><b>info@indigoluxuryresidence.com</b></a>.</p>'));
    }
    if (page === 'accessibility/index.html') {
      const lines = [
        ['p', 'Indigo Luxury Residences wants this website to be easy to use for everyone, including people with disabilities.'],
        ['h2', 'What we aim for'],
        ['p', 'We want the website to be clear to read and easy to use on phones and computers, with headings, text descriptions on images and links that work with a keyboard. It has not had a formal accessibility audit.'],
        ['h2', 'Content from other companies'],
        ['p', 'The booking and payment screens, maps and reviews come from other companies and may not be fully accessible.'],
        ['h2', 'Our apartments'],
        ['p', 'If you have mobility or other access needs, please contact us before booking and we will tell you what each apartment and building offers.'],
        ['h2', 'Contact us'],
        ['p', 'If anything on this website is hard to use, tell us and we will help. Phone or WhatsApp: +254 718 998 888. Email: info@indigoluxuryresidence.com.']
      ];
      const box = root.querySelector('.ix-text');
      box.innerHTML = '';
      lines.forEach(([tag, line]) => box.appendChild(Object.assign(document.createElement(tag), { textContent: line })));
    }
  }

  fitBooking(frame) {
    const header = this.shadowRoot.querySelector('.site-header');
    let height = 0;
    const covered = () => (header && getComputedStyle(header).position === 'sticky' ? header.getBoundingClientRect().height : 0);
    // Tells the booking screens which part of them is on screen, so pop-ups open there
    const look = () => {
      const box = frame.getBoundingClientRect();
      if (!height || !box.height) return;
      const scale = box.height / height;
      const from = Math.max(box.top, covered());
      const seen = Math.max((Math.min(box.bottom, window.innerHeight) - from) / scale, 420);
      const top = Math.max(0, Math.min((from - box.top) / scale, height - seen));
      frame.contentWindow.postMessage({ indigoViewport: { top, height: Math.min(seen, height) } }, '*');
    };
    window.addEventListener('message', (e) => {
      if (!e.data || e.source !== frame.contentWindow) return;
      if (e.data.indigoBookingHeight) {
        height = e.data.indigoBookingHeight;
        const wrap = frame.parentElement;
        if (wrap.classList.contains('ix-frame')) wrap.style.setProperty('--h', height + 'px');
        else frame.style.setProperty('height', height + 'px', 'important');
        setTimeout(look, 50);
      }
      if (e.data.indigoBookingTop) {
        const top = window.scrollY + frame.getBoundingClientRect().top - covered() - 12;
        if (top < window.scrollY) window.scrollTo({ top, behavior: 'smooth' });
      }
    });
    window.addEventListener('scroll', look, { passive: true });
    window.addEventListener('resize', look);
    setInterval(look, 800);
  }

  // Reviews move on by themselves; they pause while being read or when off screen
  slide(root) {
    root.querySelectorAll('.ix-slider').forEach((box) => {
      const track = box.querySelector('.ix-track');
      const view = box.querySelector('.ix-view');
      const dots = [...box.querySelectorAll('.ix-dots button')];
      let current = 0;
      let seen = false;
      let timer = 0;
      let startX = null;
      const show = (i) => {
        current = (i + dots.length) % dots.length;
        track.style.transform = 'translateX(-' + current * 100 + '%)';
        dots.forEach((d, n) => d.setAttribute('aria-current', String(n === current)));
      };
      const stop = () => clearInterval(timer);
      const play = () => { stop(); if (seen) timer = setInterval(() => show(current + 1), 5000); };
      dots.forEach((d, n) => d.addEventListener('click', () => { show(n); play(); }));
      view.addEventListener('pointerdown', (e) => { startX = e.clientX; stop(); });
      view.addEventListener('pointerup', (e) => {
        const moved = startX === null ? 0 : e.clientX - startX;
        if (Math.abs(moved) > 40) show(current + (moved < 0 ? 1 : -1));
        startX = null;
        play();
      });
      view.addEventListener('pointercancel', () => { startX = null; play(); });
      view.addEventListener('mouseenter', stop);
      view.addEventListener('mouseleave', play);
      new IntersectionObserver(([entry]) => { seen = entry.isIntersecting; play(); }).observe(box);
      show(0);
    });
  }

  // Light fade-and-rise as content scrolls into view, in both directions
  animate(root) {
    if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const items = root.querySelectorAll('.section-head, .card, .feature, .cta-band, .split > div, .res, .ix-contact, .ix-place, .guide-card, .amenity, '
      + '.key-facts > div, .ix-slider, .ix-google-band > .container, .ix-guide-block > h2, .map-frame, .discount-band, .acc-item, .f-grid > *');
    const enter = new IntersectionObserver((entries) => entries.forEach((entry) => {
      if (entry.isIntersecting) entry.target.classList.add('ix-in');
    }), { rootMargin: '0px 0px -40px 0px' });
    // Reset only once well out of sight, so nothing flickers at the edges
    const leave = new IntersectionObserver((entries) => entries.forEach((entry) => {
      if (entry.isIntersecting) return;
      entry.target.classList.remove('ix-in');
      entry.target.style.setProperty('--ix-y', entry.boundingClientRect.top < 0 ? '-26px' : '26px');
    }), { rootMargin: '80px 0px 80px 0px' });
    items.forEach((item) => {
      const index = [...item.parentElement.children].indexOf(item);
      item.style.setProperty('--ix-d', (index % 3) * 0.08 + 's');
      item.classList.add('ix-anim');
      enter.observe(item);
      leave.observe(item);
    });
  }

  wire(root) {
    const drawer = root.querySelector('.drawer');
    const burger = root.querySelector('#burger');
    const openDrawer = (open) => {
      drawer.classList.toggle('is-open', open);
      drawer.setAttribute('aria-hidden', String(!open));
      burger.setAttribute('aria-expanded', String(open));
    };
    const box = root.querySelector('.lightbox');
    let photos = [];
    let current = 0;
    const show = (i) => {
      current = (i + photos.length) % photos.length;
      const img = box.querySelector('img');
      img.src = photos[current].dataset.full;
      img.alt = photos[current].dataset.alt || '';
      box.querySelector('figcaption').textContent = (current + 1) + ' / ' + photos.length;
      box.classList.add('is-open');
    };
    root.addEventListener('click', (e) => {
      const t = e.target.closest('a, button');
      if (e.target === drawer) return openDrawer(false);
      if (!t) return;
      if (t.hasAttribute('data-write')) {
        const form = root.getElementById('write');
        form.hidden = false;
        t.hidden = true;
        const hint = root.querySelector('.ix-write-hint');
        hint.hidden = false;
        // A tap inside the app moves focus to its frame
        window.addEventListener('blur', () => setTimeout(() => {
          if (root.activeElement && root.activeElement === form.querySelector('iframe')) {
            form.classList.add('ix-open');
          }
        }, 400));
        if (!form.querySelector('iframe')) {
          fromPage('/testimanials', frameSrc('iframe[title="Customer Reviews"]'))
            .then((src) => showWidget(form, 'the review form', src, '/testimanials'));
        }
        return;
      }
      if (t === burger) return openDrawer(true);
      if (t.hasAttribute('data-close-drawer')) return openDrawer(false);
      const href = t.getAttribute('href') || '';
      if (href.startsWith('#') && href.length > 1) {
        const target = root.getElementById(href.slice(1));
        if (target) { e.preventDefault(); openDrawer(false); target.scrollIntoView({ behavior: 'smooth' }); }
      }
      if (t.matches('.has-sub > button')) {
        const open = t.parentElement.classList.toggle('is-open');
        t.setAttribute('aria-expanded', String(open));
      }
      if (t.matches('[data-lightbox]')) {
        photos = [...root.querySelectorAll('[data-lightbox]')];
        return show(photos.indexOf(t));
      }
      if (t.matches('.lb-close')) return box.classList.remove('is-open');
      if (t.matches('.lb-prev')) return show(current - 1);
      if (t.matches('.lb-next')) return show(current + 1);
      if (t.matches('.acc-item > button')) {
        const open = t.parentElement.classList.toggle('is-open');
        t.setAttribute('aria-expanded', String(open));
      }
      if (t.matches('.res-tab')) {
        root.querySelectorAll('.res-tab').forEach((tab) => {
          const on = tab === t;
          tab.setAttribute('aria-selected', String(on));
          tab.tabIndex = on ? 0 : -1;
          const panel = root.getElementById(tab.getAttribute('aria-controls'));
          panel.hidden = !on;
          panel.classList.toggle('is-active', on);
        });
      }
      if (t.matches('.res-thumb')) {
        const panel = t.closest('.res-panel');
        panel.querySelectorAll('.res-media source').forEach((s) => s.remove());
        const main = panel.querySelector('[data-res-main]');
        main.src = t.dataset.swap;
        main.alt = t.dataset.alt || '';
        panel.querySelectorAll('.res-thumb').forEach((b) => b.classList.toggle('is-on', b === t));
      }
    });
  }
}

// Registered under Wix's default tag name too, in case the editor keeps that name.
['indigo-home', 'wix-default-custom-element'].forEach((tag) => {
  if (!customElements.get(tag)) customElements.define(tag, class extends IndigoHome {});
});
