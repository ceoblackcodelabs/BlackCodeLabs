#!/usr/bin/env python3
"""Maintainer script (optional): writes every page of the Travel Service Iceland site as static HTML.
Content comes from the crawl in content_export/ (tidied) and the brief. The finished site never
needs this script; edit the HTML directly if you prefer. Needs Pillow only for the share images."""
import os, re, json, html, datetime
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
SITE = 'https://ceoblackcodelabs.github.io/BlackCodeLabs/BKP/ICELAND'
IMG = json.load(open(os.path.join(HERE, 'images.json'), encoding='utf-8'))
FAQS = json.load(open(os.path.join(OUT, 'data/faqs.json'), encoding='utf-8'))
REV = json.load(open(os.path.join(OUT, 'data/reviews.json'), encoding='utf-8'))
esc = html.escape
WA = '3548833777'
EMAIL = 'info@travelservice.is'
PHONE, MOBILE = '+354 88 33 777', '+354 848 7016'
LICENCE = '2026-032'
YEAR = datetime.date.today().year

# prices (mirror of config.js, used only for the text Google reads; the live figures come from config.js)
PRICES = {
 'airport-transfer': [('kef-reykjavik', 'Keflavík Airport (KEF) ↔ Reykjavík', 160, 210, 'About 45 minutes')],
 'blue-lagoon': [('one-way', 'One way: Reykjavík ↔ Blue Lagoon', 160, 220, 'About 45 minutes'), ('return', 'Return with up to 3–4 hours waiting', 350, 450, 'Half day')],
 'golden-circle': [('reykjavik-round-trip', 'Reykjavík round trip', 620, 820, 'About 6–8 hours')],
 'south-coast': [('reykjavik-round-trip', 'Reykjavík round trip', 790, 1050, 'About 9–10 hours'), ('one-way-vik', 'One way: Reykjavík → Vík', 570, 680, 'About 7–8 hours')],
 'glacier-lagoon': [('from-vik', 'From Vík (South Coast base)', 640, 850, 'About 8 hours'), ('from-reykjavik', 'Reykjavík round trip', 1150, 1450, 'About 12–14 hours')],
}
def from_price(sid):
    p = PRICES.get(sid); return min(r[2] for r in p) if p else None

def wa(text): return 'https://wa.me/%s?text=%s' % (WA, quote(text))
def u(R, p): return R + p + ('index.html' if (p == '' or p.endswith('/')) else '')

ICONS = {
 'check': '<path d="M20 6 9 17l-5-5"/>', 'x': '<path d="M18 6 6 18M6 6l12 12"/>', 'plus': '<path d="M12 5v14M5 12h14"/>', 'minus': '<path d="M5 12h14"/>',
 'arrow': '<path d="M5 12h14M12 5l7 7-7 7"/>', 'chev': '<path d="m6 9 6 6 6-6"/>', 'left': '<path d="m15 18-6-6 6-6"/>', 'right': '<path d="m9 18 6-6-6-6"/>', 'up': '<path d="m18 15-6-6-6 6"/>',
 'wa': '<path d="M3 21l1.7-5A9 9 0 1 1 8 19.4z"/><path d="M9 10c.5 2 2.5 4 5 5l1.5-1.5-2-1-1 .7a4 4 0 0 1-2-2l.7-1-1-2z"/>',
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>', 'pin': '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
 'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>', 'star': '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.9-6.2-3.3-6.2 3.3L7 14.2 2 9.3l6.9-1z"/>',
 'cal': '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>', 'plane': '<path d="M17.8 19.2 16 11l3.5-3.5a2.1 2.1 0 0 0-3-3L13 8 4.8 6.2 3.4 7.6l6.4 3.4-3.3 3.3-3-.5-1.1 1.1 3.5 2 2 3.5 1.1-1.1-.5-3 3.3-3.3 3.4 6.4z"/>',
 'car': '<path d="M5 17h14M6 17v2M18 17v2M3 13l2-6h14l2 6v4H3z"/><circle cx="7.5" cy="14.5" r=".5"/><circle cx="16.5" cy="14.5" r=".5"/>',
 'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>', 'heart': '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7Z"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 'moon': '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>', 'drop': '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5S5 13 5 15a7 7 0 0 0 7 7z"/>',
 'mountain': '<path d="m8 3 4 8 5-5 5 15H2L8 3z"/>', 'wave': '<path d="M2 12c2 0 2-2 4-2s2 2 4 2 2-2 4-2 2 2 4 2 2-2 4-2M2 18c2 0 2-2 4-2s2 2 4 2 2-2 4-2 2 2 4 2 2-2 4-2M2 6c2 0 2-2 4-2s2 2 4 2 2-2 4-2 2 2 4 2 2-2 4-2"/>',
 'ship': '<path d="M2 21c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1s1.2 1 2.5 1c2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"/><path d="M19.4 18.4 22 12H2l2.6 6.4M12 12V3M12 3 6 8h12z"/>',
 'crown': '<path d="m2 4 3 12h14l3-12-6 7-4-7-4 7-6-7zM5 20h14"/>', 'camera': '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>',
 'baby': '<circle cx="12" cy="6" r="3"/><path d="M8 21v-4H6l2-6h8l2 6h-2v4"/>', 'card': '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/>',
 'leaf': '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.4-7"/>', 'info': '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
 'link': '<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>', 'menu': '<path d="M3 12h18M3 6h18M3 18h18"/>',
 'flag': '<path d="M4 22V4M4 4c5-3 9 3 16 0v11c-7 3-11-3-16 0"/>', 'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
 'instagram': '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/>',
 'facebook': '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v8h4v-8h3l1-4h-4V8.5a.5.5 0 0 1 .5-.5z"/>', 'bag': '<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4zM3 6h18M16 10a4 4 0 0 1-8 0"/>',
 'snow': '<path d="M12 2v20M4.9 4.9l14.2 14.2M2 12h20M4.9 19.1 19.1 4.9"/>',
}
SPRITE = '<svg width="0" height="0" class="sr-only" aria-hidden="true"><defs>' + ''.join('<symbol id="i-%s" viewBox="0 0 24 24">%s</symbol>' % kv for kv in ICONS.items()) + '</defs></svg>'
def ic(n, extra=''): return '<svg class="icon%s" aria-hidden="true"><use href="#i-%s"/></svg>' % (' ' + extra if extra else '', n)

def pic(R, name, sizes='100vw', eager=False, cls=''):
    m = IMG[name]
    return ('<picture><source type="image/webp" srcset="{R}assets/img/{n}-800.webp 800w, {R}assets/img/{n}-1600.webp {w}w" sizes="{s}"/>'
            '<img src="{R}assets/img/{n}-1200.jpg" width="{w}" height="{h}" alt="{a}" {ld}{c}/></picture>').format(
        R=R, n=name, s=sizes, w=m['w'], h=m['h'], a=esc(m['alt']), ld='fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"', c=(' class="%s"' % cls) if cls else '')

# ------------------------------------------------------------------ navigation
TOURS = [('golden-circle', 'Golden Circle', 'day-tours/golden-circle/'), ('south-coast', 'South Coast', 'day-tours/south-coast/'),
         ('glacier-lagoon', 'Glacier Lagoon', 'day-tours/glacier-lagoon/'), ('south-coast-glacier-2-day', '2-Day South Coast & Glacier Lagoon', 'day-tours/south-coast-glacier-lagoon-2-day/')]
SPECIAL = [('vip-custom', 'VIP & custom trips', 'vip-custom-trips/'), ('womens-tours', 'Women’s private tours', 'womens-private-tours/'), ('cruise-ship', 'Cruise ship service', 'cruise-ship-service/')]

def header(R, path):
    cur = lambda p: ' aria-current="page"' if path == p else ''
    def sub(items):
        return ''.join('<a href="%s"%s>%s</a>' % (u(R, p), cur(p), n) for n, p in items)
    transfers = [('Keflavík airport transfer', 'airport-transfers/'), ('Blue Lagoon transfer', 'blue-lagoon-transfer/')]
    tours = [('All day tours', 'day-tours/')] + [(n, p) for _, n, p in TOURS] + [(n, p) for _, n, p in SPECIAL]
    good = [('Good to know', 'good-to-know/'), ('Daylight by month', 'good-to-know/daylight/'), ('What to bring', 'good-to-know/what-to-bring/'), ('FAQs', 'good-to-know/faqs/'), ('Useful websites', 'good-to-know/useful-websites/'), ('Experiences', 'experiences/')]
    menu = ('<li class="has-sub"><button type="button" aria-expanded="false" aria-haspopup="true">Transfers %s</button><div class="sub">%s</div></li>' % (ic('chev'), sub(transfers)) +
            '<li class="has-sub"><button type="button" aria-expanded="false" aria-haspopup="true">Day tours %s</button><div class="sub">%s</div></li>' % (ic('chev'), sub(tours)) +
            '<li class="has-sub"><button type="button" aria-expanded="false" aria-haspopup="true">Plan your trip %s</button><div class="sub">%s</div></li>' % (ic('chev'), sub(good)) +
            ''.join('<li><a href="%s"%s>%s</a></li>' % (u(R, p), cur(p), n) for n, p in [('Reviews', 'reviews/'), ('About', 'about/'), ('Contact', 'contact/')]))
    drawer = ''.join('<a class="dl%s" href="%s">%s</a>' % (' sub-item' if sub_ else '', u(R, p), n) for n, p, sub_ in
                     [('Airport transfer', 'airport-transfers/', 0), ('Blue Lagoon transfer', 'blue-lagoon-transfer/', 0), ('Day tours', 'day-tours/', 0)] + [(n, p, 1) for _, n, p in TOURS] +
                     [(n, p, 0) for _, n, p in SPECIAL] + [('Experiences', 'experiences/', 0), ('Good to know', 'good-to-know/', 0), ('Reviews', 'reviews/', 0), ('About', 'about/', 0), ('Contact', 'contact/', 0)])
    return f'''<!-- partial:header -->
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="container nav">
<a class="brand" href="{u(R, '')}" aria-label="Travel Service Iceland, home"><img src="{R}assets/img/logo.png" alt="" width="30" height="41"/><span class="brand-name">Travel Service<small>ICELAND</small></span></a>
<nav aria-label="Main"><ul class="menu">{menu}</ul></nav>
<div class="nav-actions"><a class="btn btn-primary btn-sm btn-header" href="{u(R, 'book-online/')}">Book online</a><button class="burger" id="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">{ic('menu')}</button></div>
</div></header>
<div class="drawer" id="drawer" aria-hidden="true"><div class="drawer-panel" role="dialog" aria-modal="true" aria-label="Menu">
<div class="drawer-head"><span class="brand-name">Travel Service<small>ICELAND</small></span><button class="burger" style="display:inline-flex" type="button" data-close-drawer aria-label="Close menu">{ic('x')}</button></div>
{drawer}<a class="btn btn-primary btn-block" href="{u(R, 'book-online/')}">Book online</a><a class="btn btn-wa btn-block" href="{wa('Hello Ruth, I’d like to ask about a tour or transfer in Iceland.')}" target="_blank" rel="noopener noreferrer">{ic('wa')} WhatsApp us</a>
</div></div>
<!-- /partial:header -->'''

def footer(R):
    col = lambda items: ''.join('<li><a href="%s">%s</a></li>' % (u(R, p), n) for n, p in items)
    return f'''<!-- partial:footer -->
<footer class="site-footer"><div class="container"><div class="f-grid">
<div class="f-brand"><a class="brand brand-light" href="{u(R, '')}"><img src="{R}assets/img/logo.png" alt="" width="30" height="41" loading="lazy"/><span class="brand-name">Travel Service<small>ICELAND</small></span></a>
<p>Private tours and airport transfers in Iceland with a trusted local driver. Run by Ruth and Kristófer in Reykjavík.</p>
<a class="licence" href="https://www.ferdamalastofa.is/en/licences-legislation/valid-licences/list-of-day-tour-providers" target="_blank" rel="noopener noreferrer"><img src="{R}assets/img/licence-badge-800.webp" alt="Icelandic Tourist Board authorised day tour provider badge" width="64" height="66" loading="lazy"/><span>Authorised day tour provider<br/><b>Licence {LICENCE}</b></span></a>
<div class="socials"><a href="https://www.instagram.com/travelservice_iceland" target="_blank" rel="noopener noreferrer" aria-label="Travel Service Iceland on Instagram">{ic('instagram')}</a><a href="https://www.facebook.com/touristservice.is" target="_blank" rel="noopener noreferrer" aria-label="Travel Service Iceland on Facebook">{ic('facebook')}</a></div></div>
<div><h2>Transfers &amp; tours</h2><ul class="f-links">{col([('Airport transfer', 'airport-transfers/'), ('Blue Lagoon transfer', 'blue-lagoon-transfer/'), ('Golden Circle', 'day-tours/golden-circle/'), ('South Coast', 'day-tours/south-coast/'), ('Glacier Lagoon', 'day-tours/glacier-lagoon/'), ('VIP & custom trips', 'vip-custom-trips/'), ('Women’s private tours', 'womens-private-tours/'), ('Cruise ship service', 'cruise-ship-service/')])}</ul></div>
<div><h2>Plan your trip</h2><ul class="f-links">{col([('Book online', 'book-online/'), ('Good to know', 'good-to-know/'), ('Daylight by month', 'good-to-know/daylight/'), ('FAQs', 'good-to-know/faqs/'), ('Experiences', 'experiences/'), ('Reviews', 'reviews/'), ('About us', 'about/')])}</ul></div>
<div><h2>Contact</h2><ul class="f-contact">
<li>{ic('phone')}<span><a href="tel:+3548833777">{PHONE}</a> (WhatsApp)<br/><a href="tel:+3548487016">{MOBILE}</a></span></li>
<li>{ic('mail')}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>{ic('pin')}<span>Reykjavík, Iceland</span></li></ul>
<ul class="f-links f-legal-links">{col([('Terms', 'terms/'), ('Cancellation & refunds', 'cancellation-refunds/'), ('Child seats & safety', 'child-seats-safety/'), ('Privacy', 'privacy/')])}</ul></div>
</div>
<div class="f-bottom"><span>© {YEAR} Travel Service Iceland · Private tours, airport transfers and VIP travel</span><a href="https://safetravel.is/" target="_blank" rel="noopener noreferrer">Check Safetravel.is before you drive</a></div>
</div></footer>
<!-- /partial:footer -->'''

def overlays():
    return f'''<!-- partial:overlays -->
<a class="chat-fab" href="https://wa.me/{WA}" target="_blank" rel="noopener noreferrer" aria-label="Chat with Travel Service Iceland on WhatsApp">{ic('wa')}</a>
<button class="back-top" type="button" aria-label="Back to top">{ic('up')}</button>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<figure class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer"><button class="lb-btn lb-close" type="button" aria-label="Close photos">{ic('x')}</button><button class="lb-btn lb-prev" type="button" aria-label="Previous photo">{ic('left')}</button><img src="data:," alt=""/><button class="lb-btn lb-next" type="button" aria-label="Next photo">{ic('right')}</button><figcaption></figcaption></figure>
<!-- /partial:overlays -->'''

CSP = "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https:; connect-src 'self' https:; frame-src https://www.google.com https://maps.google.com; form-action 'self' https:; base-uri 'self'; object-src 'none'"

def ld_org():
    return {"@context": "https://schema.org", "@type": "TravelAgency", "name": "Travel Service Iceland", "url": SITE + '/', "logo": SITE + '/assets/img/logo.png',
            "image": SITE + '/assets/img/glacier-lagoon-sunset-1200.jpg', "telephone": "+3548833777", "email": EMAIL,
            "address": {"@type": "PostalAddress", "addressLocality": "Reykjavík", "addressCountry": "IS"}, "areaServed": "Iceland",
            "founder": [{"@type": "Person", "name": "Ruth Nadala Pétursdóttir Alexandersson"}, {"@type": "Person", "name": "Kristófer Alexandersson"}],
            "hasCredential": {"@type": "EducationalOccupationalCredential", "name": "Authorised day tour provider, Icelandic Tourist Board", "identifier": LICENCE},
            "sameAs": ["https://www.instagram.com/travelservice_iceland", "https://www.facebook.com/touristservice.is"]}
def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + '/' + p} for i, (n, p) in enumerate(items)]}
def crumbs_html(R, items):
    out = ['<span aria-current="page">%s</span>' % esc(n) if i == len(items) - 1 else '<a href="%s">%s</a>' % (u(R, p), esc(n)) for i, (n, p) in enumerate(items)]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">/</span>'.join(out) + '</nav>'
def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f['q'], "acceptedAnswer": {"@type": "Answer", "text": f['a']}} for f in items]}

OG_JOBS = []
SCRIPTS = ['config', 'calculator', 'api', 'forms', 'booking', 'assistant', 'main']
def page(path, title, desc, body, ld=None, og='glacier-lagoon-sunset', kicker='Private tours & airport transfers', ctx='a tour or transfer', noindex=False, preload=None):
    R = '../' * path.count('/')
    full = title if title.endswith('Travel Service Iceland') else title + ' | Travel Service Iceland'
    ogname = (path.strip('/').replace('/', '-') or 'home') + '.jpg'
    OG_JOBS.append((ogname, og, kicker, re.sub(r' \| Travel Service Iceland$', '', title)))
    lds = [ld_org()] + (ld if isinstance(ld, list) else ([ld] if ld else []))
    pre = ('<link rel="preload" as="image" type="image/webp" imagesrcset="{R}assets/img/{n}-800.webp 800w, {R}assets/img/{n}-1600.webp 1600w" imagesizes="100vw"/>\n'.format(R=R, n=preload)) if preload else ''
    url = SITE + '/' + path
    doc = f'''<!DOCTYPE html>
<html lang="en" class="no-js" data-root="{R}">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<meta http-equiv="Content-Security-Policy" content="{CSP}"/>
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}"/>
{'<meta name="robots" content="noindex, nofollow"/>' if noindex else ''}<link rel="canonical" href="{url}"/>
<link rel="alternate" hreflang="en" href="{url}"/><link rel="alternate" hreflang="x-default" href="{url}"/>
<meta name="theme-color" content="#3f3d73"/>
<meta property="og:type" content="website"/><meta property="og:site_name" content="Travel Service Iceland"/><meta property="og:locale" content="en_GB"/>
<meta property="og:title" content="{esc(full)}"/><meta property="og:description" content="{esc(desc)}"/><meta property="og:url" content="{url}"/>
<meta property="og:image" content="{SITE}/assets/og/{ogname}"/><meta property="og:image:width" content="1200"/><meta property="og:image:height" content="630"/><meta property="og:image:alt" content="{esc(full)}"/>
<meta name="twitter:card" content="summary_large_image"/><meta name="twitter:title" content="{esc(full)}"/><meta name="twitter:description" content="{esc(desc)}"/><meta name="twitter:image" content="{SITE}/assets/og/{ogname}"/>
<link rel="icon" type="image/png" href="{R}assets/img/favicon.png"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Sora:wght@500;600;700&amp;display=swap"/>
{pre}<link rel="stylesheet" href="{R}assets/css/tokens.css"/><link rel="stylesheet" href="{R}assets/css/base.css"/><link rel="stylesheet" href="{R}assets/css/components.css"/><link rel="stylesheet" href="{R}assets/css/pages.css"/><link rel="stylesheet" href="{R}assets/css/iceland.css"/>
{''.join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False).replace('</', '<\\/') for x in lds)}{''.join('<script src="%sassets/js/%s.js" defer></script>' % (R, s) for s in SCRIPTS)}
</head>
<body data-wa-context="{esc(ctx)}">
{SPRITE}
{header(R, path)}
<main id="main">
{body}
</main>
{footer(R)}
{overlays()}
</body>
</html>
'''
    f = os.path.join(OUT, path, 'index.html')
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w', encoding='utf-8').write(doc)

# ------------------------------------------------------------------ building blocks
def head(eyebrow, title, text='', center=False):
    return '<div class="section-head%s reveal"><p class="eyebrow">%s</p><h2>%s</h2>%s</div>' % (' center' if center else '', esc(eyebrow), title, ('<p class="lead">%s</p>' % text) if text else '')

def page_hero(R, title, lead, crumbs, eyebrow='', img=None):
    if img:
        return f'''<section class="tour-hero">{pic(R, img, '100vw', eager=True)}<div class="container tour-hero-in">{crumbs_html(R, crumbs)}{('<p class="eyebrow">%s</p>' % esc(eyebrow)) if eyebrow else ''}<h1>{esc(title)}</h1>{('<p class="lead">%s</p>' % lead) if lead else ''}</div></section>'''
    return '<section class="page-hero"><div class="container">%s%s<h1>%s</h1>%s</div></section>' % (crumbs_html(R, crumbs), ('<p class="eyebrow">%s</p>' % esc(eyebrow)) if eyebrow else '', esc(title), ('<p class="lead">%s</p>' % lead) if lead else '')

def checklist(items, icon='check'):
    return '<ul class="list-check">' + ''.join('<li>%s<span>%s</span></li>' % (ic(icon), x) for x in items) + '</ul>'

def faq_html(items):
    return '<div class="acc">' + ''.join('<div class="acc-item"><button type="button" aria-expanded="false">%s%s</button><div class="acc-panel"><div><p>%s</p></div></div></div>' % (esc(f['q']), ic('plus'), esc(f['a'])) for f in items) + '</div>'

def price_table(sid):
    rows = PRICES.get(sid)
    if not rows:
        return ''
    body = ''.join(f'<tr><th scope="row">{esc(l)}<small>{esc(d)}</small></th><td><b data-price="{sid}" data-route="{rid}" data-band="small">€{s:,}</b></td><td><b data-price="{sid}" data-route="{rid}" data-band="large">€{g:,}</b></td></tr>' for rid, l, s, g, d in rows)
    return f'''<div class="price-table-wrap"><div class="pt-head"><p class="muted">Prices are per vehicle, not per person, and include a private vehicle, professional driver-guide, fuel, parking and taxes.</p><div class="seg" data-cur-toggle role="group" aria-label="Currency"><button type="button" data-cur="EUR" aria-pressed="true">EUR</button><button type="button" data-cur="ISK" aria-pressed="false">ISK</button></div></div>
<table class="price-table"><caption class="sr-only">Prices per vehicle</caption><thead><tr><th scope="col">Option</th><th scope="col">1–4 passengers</th><th scope="col">5–7 passengers</th></tr></thead><tbody>{body}</tbody></table>
<p class="muted small">Groups larger than 7 need a bigger vehicle: <a class="link" href="{{R}}contact/index.html">ask for a quote</a>.</p></div>'''

def quick_book(R, sid, name, policy):
    rows = PRICES.get(sid)
    route = ''
    if rows and len(rows) > 1:
        route = '<div class="field"><label for="qb-route">Option</label><select id="qb-route" name="route">%s</select></div>' % ''.join('<option value="%s">%s</option>' % (rid, esc(l)) for rid, l, s, g, d in rows)
    elif rows:
        route = '<input type="hidden" name="route" value="%s"/>' % rows[0][0]
    else:
        route = '<input type="hidden" name="route" value=""/>'
    head_ = ('<div class="qb-head"><span>From</span><b data-price="%s">€%s</b><span>per vehicle</span></div>' % (sid, '{:,}'.format(from_price(sid)))) if rows else '<div class="qb-head"><b>Price on request</b><span>Tailored to your plans</span></div>'
    canc = 'Free cancellation up to 24 hours before pick-up.' if policy == 'short' else 'Free cancellation up to 5 days before the tour.'
    return f'''<aside class="booking-panel quick-book" id="book" data-quick-book="{sid}" aria-label="Price and booking for {esc(name)}">{head_}
{route}<div class="field"><label for="qb-date">Date</label><input id="qb-date" name="date" type="date"/></div>
<div class="field"><span class="label">Passengers</span><div class="stepper"><button type="button" data-pax="-1" aria-label="Fewer passengers">{ic('minus')}</button><output data-pax-out aria-live="polite">2 passengers</output><button type="button" data-pax="1" aria-label="More passengers">{ic('plus')}</button></div></div>
<div class="qb-cur"><span class="label">Currency</span><div class="seg" role="group" aria-label="Currency"><button type="button" data-cur="EUR" aria-pressed="true">EUR</button><button type="button" data-cur="ISK" aria-pressed="false">ISK</button></div></div>
<div class="qb-out" data-q-out aria-live="polite"></div>
<a class="btn btn-primary btn-block" data-q-continue href="{u(R, 'book-online/')}">Continue booking {ic('arrow')}</a>
<a class="btn btn-wa btn-block" data-q-wa href="https://wa.me/{WA}" target="_blank" rel="noopener noreferrer">{ic('wa')} Ask on WhatsApp</a>
<p class="qb-note">{ic('shield')} {canc} Pay by card through a secure link, or cash/card on the day for transfers.</p></aside>'''

def cta(R, title='Ready to explore Iceland?', text='See your price instantly and send your request in under two minutes. Ruth and Kristófer reply quickly on WhatsApp.'):
    return f'<section class="section-tight"><div class="container"><div class="cta-band reveal"><div><h2>{esc(title)}</h2><p>{esc(text)}</p></div><div class="actions"><a class="btn btn-gold" href="{u(R, "book-online/")}">Book online</a><a class="btn btn-light" href="{wa("Hello Ruth, I’d like to plan a trip in Iceland.")}" target="_blank" rel="noopener noreferrer">{ic("wa")} WhatsApp us</a></div></div></div></section>'

def rating_badge():
    g = REV['google']
    return f'<a class="rating-badge" href="{g["url"]}" target="_blank" rel="noopener noreferrer" aria-label="Rated {g["rating"]:.1f} out of 5 on Google from {g["count"]} reviews"><span class="g">G</span><span><b>{g["rating"]:.1f}</b> <span class="stars" aria-hidden="true">★★★★★</span><br/><small>{g["count"]} Google reviews</small></span></a>'

def card(R, href, img, title, text, chip='', price_sid=None, kind=''):
    price = (f'<div class="price-line"><span><small>From </small><b data-price="{price_sid}">€{from_price(price_sid):,}</b><small> per vehicle</small></span><span class="link">View</span></div>' if price_sid and from_price(price_sid)
             else '<div class="price-line"><small>Price on request</small><span class="link">View</span></div>')
    return f'<a class="card reveal" href="{u(R, href)}"{(" data-tour-card data-kind=%s" % chr(34) + kind + chr(34)) if kind else ""}><div class="card-media">{pic(R, img, "(max-width: 680px) 100vw, 33vw")}{("<span class=%schip%s>%s</span>" % (chr(34), chr(34), chip)) if chip else ""}</div><div class="card-body"><h3>{esc(title)}</h3><p class="muted">{esc(text)}</p>{price}</div></a>'

def tour_layout(R, sid, name, policy, main_html, gallery):
    gal = ''
    if gallery:
        gal = '<div class="gallery">' + ''.join('<button type="button" data-lightbox="g" data-full="%sassets/img/%s-1600.webp" data-alt="%s" aria-label="Open photo %d of %d">%s</button>' % (R, g, esc(IMG[g]['alt']), i + 1, len(gallery), pic(R, g, '(max-width: 680px) 100vw, 50vw')) for i, g in enumerate(gallery[:5])) + '</div>'
    mob = ('<div class="mobile-book"><div><small>From</small><b data-price="%s">€%s</b></div><a class="btn btn-primary" href="#book">See price</a></div>' % (sid, '{:,}'.format(from_price(sid)))) if from_price(sid) else '<div class="mobile-book"><div><small>Price</small><b>On request</b></div><a class="btn btn-primary" href="#book">Get a quote</a></div>'
    return f'<div class="container">{gal}</div><div class="container apt-layout"><div class="apt-main">{main_html}</div>{quick_book(R, sid, name, policy)}</div>{mob}'

def section(title, inner, sid=None):
    return f'<section aria-labelledby="h-{sid}"><h2 id="h-{sid}">{title}</h2>{inner}</section>'

def stops(items):
    return '<div class="stops">' + ''.join(f'<article class="stop reveal">{("<div class=%sstop-img%s>%s</div>" % (chr(34), chr(34), img)) if img else ""}<div class="stop-body"><h3>{esc(t)}</h3>{"".join("<p>%s</p>" % esc(p) for p in ps)}{("<p class=%snote%s>%s %s</p>" % (chr(34), chr(34), ic("info"), esc(n))) if n else ""}</div></article>' for t, ps, img, n in items) + '</div>'

def cross(R, items):
    return '<section class="section-tight bg-mist"><div class="container">' + head('Pairs well with', 'Make a day of it') + '<div class="grid grid-3">' + ''.join(card(R, *x) for x in items) + '</div></div></section>'

# ------------------------------------------------------------------ pages
def home():
    R = ''
    body = f'''<section class="hero">{pic(R, 'glacier-lagoon-sunset', '100vw', eager=True)}
<div class="container hero-inner" data-hero><p class="tagline">Licensed private tour provider · Reykjavík</p><h1>Private tours and airport transfers in Iceland</h1>
<p class="lead">Explore Iceland in comfort with a trusted local driver. Your own vehicle, your own pace, and one honest price for the whole car.</p>
<div class="hero-actions"><a class="btn btn-gold" href="book-online/index.html">See prices &amp; book</a><a class="btn btn-light" href="{wa('Hello Ruth, I’d like to book an airport transfer or tour in Iceland.')}" target="_blank" rel="noopener noreferrer">{ic('wa')} WhatsApp us</a></div></div></section>
<div class="trust-strip"><div class="container trust-row">
<div>{ic('shield')}<span><b>Licensed</b> by the Icelandic Tourist Board</span></div><div>{ic('car')}<span><b>Private vehicle</b> priced per car, not per person</span></div>
<div>{ic('plane')}<span><b>Flight tracking</b> and meet &amp; greet at KEF</span></div><div>{ic('baby')}<span><b>Free child seats</b> on request</span></div>
<div>{rating_badge()}</div></div></div>'''
    services = [('airport-transfers/', 'airport-arrivals', 'Keflavík airport transfer', 'Meet & greet in the arrivals hall, flight tracking and door-to-door drop-off. About 45 minutes to Reykjavík.', 'Transfer', 'airport-transfer'),
                ('blue-lagoon-transfer/', 'blue-lagoon', 'Blue Lagoon transfer', 'One way, or return with your driver waiting while you bathe. Easy to combine with your airport transfer.', 'Transfer', 'blue-lagoon'),
                ('day-tours/golden-circle/', 'gullfoss', 'Golden Circle', 'Þingvellir, Geysir and Gullfoss at your own pace, with optional lunch in a tomato greenhouse.', 'Day tour · 6–8 h', 'golden-circle'),
                ('day-tours/south-coast/', 'south-coast-sunset', 'South Coast', 'Seljalandsfoss, Skógafoss, the black sand beach at Reynisfjara, Vík and a glacier.', 'Day tour · 9–10 h', 'south-coast'),
                ('day-tours/glacier-lagoon/', 'glacier-lagoon-sunset', 'Glacier Lagoon', 'Icebergs at Jökulsárlón and Diamond Beach, with a seasonal ice cave add-on.', 'Day tour · from Vík or Reykjavík', 'glacier-lagoon'),
                ('vip-custom-trips/', 'vehicle-interior-wide', 'VIP & custom trips', 'Discreet, fully personalised travel in premium vehicles, from one day to a full itinerary.', 'Tailor-made', None)]
    body += '<section class="section"><div class="container">' + head('Transfers & day tours', 'Where would you like to go?', 'Every trip is private. Prices are for the whole vehicle, for 1–4 or 5–7 passengers.') + '<div class="grid grid-3">' + ''.join(card(R, h, i, t, d, c, p) for h, i, t, d, c, p in services) + '</div><div class="center" style="margin-top:2rem"><a class="btn btn-ghost" href="day-tours/index.html">All tours and services ' + ic('arrow') + '</a></div></div></section>'
    body += f'''<section class="section bg-mist"><div class="container split"><div class="split-media reveal">{pic(R, 'founders', '(max-width: 820px) 100vw, 50vw')}<div class="float-card"><b>Ruth &amp; Kristófer</b><span>Your hosts in Iceland</span></div></div>
<div class="reveal"><p class="eyebrow">Travel Service Iceland</p><h2>Your journey, your way</h2>
<p class="lead" style="margin-top:1rem">We are a licensed private tour provider for families, couples, solo travellers and small groups who want personal attention and local insight, far beyond a bus tour.</p>
<p class="muted">No rushing, no crowds. Whether it is the Golden Circle, the South Coast, the Glacier Lagoon, a hot spring or your own itinerary, every trip is planned around your interests and pace. We don’t just drive: we guide, look after you and share the stories behind the landscape.</p>
{checklist(['Licensed local professionals', 'Private, flexible itineraries', 'Premium comfort and personal service', 'Honest pricing and clear communication'])}
<div class="hero-actions"><a class="btn btn-dark" href="about/index.html">Meet Ruth &amp; Kristófer</a></div></div></div></section>'''
    body += f'''<section class="section"><div class="container">{head('Popular routes', 'Prices at a glance', 'Per vehicle, including private driver-guide, fuel, parking and taxes.')}
<div class="glance reveal"><div class="pt-head"><span></span><div class="seg" data-cur-toggle role="group" aria-label="Currency"><button type="button" data-cur="EUR" aria-pressed="true">EUR</button><button type="button" data-cur="ISK" aria-pressed="false">ISK</button></div></div>
<table class="price-table"><caption class="sr-only">Prices per vehicle</caption><thead><tr><th scope="col">Trip</th><th scope="col">1–4 passengers</th><th scope="col">5–7 passengers</th><th scope="col"><span class="sr-only">Book</span></th></tr></thead><tbody>'''
    rows = [('airport-transfer', 'kef-reykjavik', 'Keflavík Airport ↔ Reykjavík', 'airport-transfers/'), ('blue-lagoon', 'one-way', 'Blue Lagoon, one way', 'blue-lagoon-transfer/'), ('blue-lagoon', 'return', 'Blue Lagoon, return with waiting', 'blue-lagoon-transfer/'),
            ('golden-circle', 'reykjavik-round-trip', 'Golden Circle day tour', 'day-tours/golden-circle/'), ('south-coast', 'reykjavik-round-trip', 'South Coast day tour', 'day-tours/south-coast/'), ('south-coast', 'one-way-vik', 'South Coast, one way to Vík', 'day-tours/south-coast/'),
            ('glacier-lagoon', 'from-vik', 'Glacier Lagoon from Vík', 'day-tours/glacier-lagoon/'), ('glacier-lagoon', 'from-reykjavik', 'Glacier Lagoon from Reykjavík', 'day-tours/glacier-lagoon/')]
    for sid, rid, label, href in rows:
        r = [x for x in PRICES[sid] if x[0] == rid][0]
        body += f'<tr><th scope="row"><a href="{href}index.html">{esc(label)}</a></th><td><b data-price="{sid}" data-route="{rid}" data-band="small">€{r[2]:,}</b></td><td><b data-price="{sid}" data-route="{rid}" data-band="large">€{r[3]:,}</b></td><td><a class="btn btn-sm btn-ghost" href="book-online/index.html?service={sid}&amp;route={rid}">Book</a></td></tr>'
    body += '</tbody></table></div></div></section>'
    body += f'''<section class="section bg-indigo"><div class="container">{head('Special journeys', 'Tours shaped around who you are')}<div class="grid grid-3">
<a class="feature dark reveal" href="womens-private-tours/index.html"><div class="ic">{ic('heart')}</div><h3>Women’s private tours</h3><p>Guided all year by an experienced local woman guide: waterfalls, geothermal baths and hidden places.</p></a>
<a class="feature dark reveal" href="cruise-ship-service/index.html"><div class="ic">{ic('ship')}</div><h3>Cruise ship service</h3><p>Private excursions timed to your hours in port, April to October.</p></a>
<a class="feature dark reveal" href="vip-custom-trips/index.html"><div class="ic">{ic('crown')}</div><h3>VIP &amp; custom</h3><p>Premium vehicles, discreet driver-guides and itineraries designed entirely around you.</p></a></div></div></section>'''
    body += f'''<section class="section"><div class="container split"><div class="reveal"><p class="eyebrow">Our vehicles</p><h2>Clean, comfortable and private</h2>
<p class="lead" style="margin-top:1rem">Travel in modern, well-maintained vehicles with leather seats and room for luggage.</p>
{checklist(['Mercedes-Benz for up to 6 passengers', 'Toyota Proace for up to 7 passengers', '4x4 for the South Coast', 'Free child safety seats: tell us the ages'], 'car')}</div>
<div class="vehicle-grid reveal">{pic(R, 'vehicle-mercedes-vito', '(max-width: 820px) 100vw, 50vw')}{pic(R, 'vehicle-interior', '(max-width: 820px) 50vw, 25vw')}{pic(R, 'vehicle-toyota-proace', '(max-width: 820px) 50vw, 25vw')}</div></div></section>'''
    body += f'''<section class="section bg-mist"><div class="container">{head('Good to know', 'Plan with confidence')}<div class="grid grid-4">
<a class="feature reveal" href="good-to-know/daylight/index.html"><div class="ic">{ic('sun')}</div><h3>Daylight by month</h3><p>From about 4 hours in December to 21 in June.</p></a>
<a class="feature reveal" href="good-to-know/what-to-bring/index.html"><div class="ic">{ic('bag')}</div><h3>What to bring</h3><p>Layers, waterproofs and swimwear for the lagoons.</p></a>
<a class="feature reveal" href="good-to-know/faqs/index.html"><div class="ic">{ic('info')}</div><h3>FAQs</h3><p>Payments, cancellations, child seats and flights.</p></a>
<a class="feature reveal" href="experiences/index.html"><div class="ic">{ic('drop')}</div><h3>Experiences</h3><p>Whale watching, spas and Iceland’s swimming pools.</p></a></div></div></section>'''
    body += cta(R)
    page('', 'Private Tours & Airport Transfers in Iceland | Travel Service Iceland', 'Private tours and Keflavík airport transfers in Iceland with a trusted local driver. Golden Circle, South Coast, Glacier Lagoon and Blue Lagoon. Prices per vehicle, book online.',
         body, og='glacier-lagoon-sunset', kicker='Private tours · Airport transfers', preload='glacier-lagoon-sunset')

def airport():
    R = '../'
    sid, name = 'airport-transfer', 'Keflavík airport transfer'
    main = section('Comfort from door to door', '<p>Start or end your Iceland journey the easy, stress-free way. We run reliable private transfers between Keflavík International Airport (KEF) and Reykjavík or the surrounding areas: on time, comfortable and personal.</p><p>Arriving after a long flight or catching an early departure? Your English-speaking driver waits in the arrivals hall with a sign showing your name and helps with your luggage.</p>', 'intro')
    main += section('What you can expect', checklist(['Private vehicle, no shared rides', 'Meet &amp; greet at the airport or your hotel lobby', 'Flight tracking: we monitor your flight and wait if it’s delayed', 'Door-to-door drop-off anywhere in Reykjavík or nearby', 'Early mornings, late nights or any time you need']), 'expect')
    main += section('Prices', price_table(sid).replace('{R}', R), 'prices')
    main += section('Pick-up and drop-off', '<div class="two-col">' + checklist(['Keflavík International Airport (KEF)', 'Hotels and Airbnbs in Reykjavík', 'Reykjavík city centre', 'Surrounding areas, on request'], 'pin') + checklist(['Solo travellers', 'Couples and families', 'Business travellers and VIP guests', 'Groups with special luggage', 'Late arrivals and early departures'], 'users') + '</div><p class="muted">Available daily, all year. Booking in advance is recommended.</p>', 'pickup')
    main += section('Paying', '<p>Pay by cash, credit or debit card on the day of your transfer, or in advance through a secure card payment link (Visa and Mastercard).</p>', 'pay')
    faqs = [f for f in FAQS if any(k in f['q'] for k in ['delayed', 'meet me', 'child seats', 'per person', 'cancellation'])]
    main += section('Questions', faq_html(faqs), 'faq')
    body = page_hero(R, 'Keflavík Airport Transfer to Reykjavík', 'Private pick-up at KEF with meet &amp; greet and flight tracking. About 45 minutes to the capital area, from €160 per vehicle.', [('Home', ''), ('Airport transfer', 'airport-transfers/')], 'Private transfer · KEF ↔ Reykjavík', 'airport-arrivals')
    body += tour_layout(R, sid, name, 'short', main, ['airport-arrivals', 'vehicle-mercedes-vito', 'vehicle-interior', 'vehicle-toyota-proace', 'child-seats'])
    body += cross(R, [('blue-lagoon-transfer/', 'blue-lagoon', 'Add the Blue Lagoon', 'The lagoon is about 15 minutes from the airport. Stop on your way in or out.', 'Transfer', 'blue-lagoon'),
                      ('day-tours/golden-circle/', 'gullfoss', 'Golden Circle', 'Iceland’s classic day tour, private and at your pace.', 'Day tour', 'golden-circle'),
                      ('day-tours/south-coast/', 'south-coast-sunset', 'South Coast', 'Waterfalls, black sand beaches and a glacier in one day.', 'Day tour', 'south-coast')])
    trip = {"@context": "https://schema.org", "@type": "TouristTrip", "name": "Private Keflavík airport transfer", "description": "Private transfer between Keflavík International Airport (KEF) and Reykjavík with meet & greet and flight tracking.", "touristType": "Travellers arriving or departing Iceland",
            "offers": [{"@type": "Offer", "name": "1–4 passengers", "price": 160, "priceCurrency": "EUR"}, {"@type": "Offer", "name": "5–7 passengers", "price": 210, "priceCurrency": "EUR"}], "provider": {"@type": "TravelAgency", "name": "Travel Service Iceland"}}
    page('airport-transfers/', 'Keflavík Airport Transfer to Reykjavík – Private Pick-up', 'Private Keflavík airport transfer to Reykjavík: meet & greet in arrivals, flight tracking, door-to-door. €160 for 1–4 passengers, €210 for 5–7, per vehicle.', body,
         ld=[trip, faq_ld(faqs), crumbs_ld([('Home', ''), ('Airport transfer', 'airport-transfers/')])], og='airport-arrivals', kicker='Private transfer · KEF ↔ Reykjavík', ctx='a Keflavík airport transfer')

def blue_lagoon():
    R = '../'
    sid = 'blue-lagoon'
    main = section('Iceland’s geothermal wonder', '<p>The Blue Lagoon (Bláa Lónið) formed in 1976 next to the Svartsengi geothermal power plant and has grown into one of Iceland’s best-known attractions. Relax in warm, mineral-rich water, try the white silica mud mask and watch the steam rise from the lava fields.</p>', 'intro')
    main += section('Getting there', checklist(['About 15 minutes from Keflavík International Airport (KEF)', 'About 45 minutes from Reykjavík city centre', 'On the return option your driver waits for you, up to 3–4 hours'], 'car') +
                    '<div class="notice">' + ic('info') + '<span><b>Admission is not included.</b> Our service covers transport only. Book your Blue Lagoon tickets in advance at <a class="link" href="https://www.bluelagoon.com/" target="_blank" rel="noopener noreferrer">bluelagoon.com</a>.</span></div>', 'getting')
    main += section('Prices', price_table(sid).replace('{R}', R), 'prices')
    main += section('Combine it with your airport transfer', '<p>The lagoon is right by the airport, so many guests stop on the way from KEF to Reykjavík, or on the way back to their flight. Tell us your flight times and we’ll plan it for you.</p>', 'combine')
    faqs = [f for f in FAQS if any(k in f['q'] for k in ['entrance', 'per person', 'cancellation', 'child seats'])]
    main += section('Questions', faq_html(faqs), 'faq')
    body = page_hero(R, 'Blue Lagoon Transfer from Reykjavík', 'One way or return with waiting time, in your own private vehicle. Easy to combine with your Keflavík airport transfer.', [('Home', ''), ('Blue Lagoon transfer', 'blue-lagoon-transfer/')], 'Private transfer', 'blue-lagoon')
    body += tour_layout(R, sid, 'Blue Lagoon transfer', 'short', main, ['blue-lagoon', 'blue-lagoon-bathing', 'blue-lagoon-panorama', 'blue-lagoon-sign', 'vehicle-mercedes-vito'])
    body += cross(R, [('airport-transfers/', 'airport-arrivals', 'Keflavík airport transfer', 'Meet & greet, flight tracking, door to door.', 'Transfer', 'airport-transfer'),
                      ('experiences/wellness-spa/', 'sky-lagoon', 'More spas and lagoons', 'Sky Lagoon, Fontana, Secret Lagoon and Krauma.', 'Experiences', None),
                      ('day-tours/golden-circle/', 'gullfoss', 'Golden Circle', 'Add the Secret Lagoon hot spring to your day.', 'Day tour', 'golden-circle')])
    trip = {"@context": "https://schema.org", "@type": "TouristTrip", "name": "Private Blue Lagoon transfer", "description": "Private transfer between Reykjavík and the Blue Lagoon, one way or return with waiting time.",
            "offers": [{"@type": "Offer", "name": "One way, 1–4 passengers", "price": 160, "priceCurrency": "EUR"}, {"@type": "Offer", "name": "Return with waiting, 1–4 passengers", "price": 350, "priceCurrency": "EUR"}], "provider": {"@type": "TravelAgency", "name": "Travel Service Iceland"}}
    page('blue-lagoon-transfer/', 'Blue Lagoon Transfer from Reykjavík – Private, One Way or Return', 'Private Blue Lagoon transfer from Reykjavík or Keflavík airport: one way from €160 or return with your driver waiting from €350, per vehicle.', body,
         ld=[trip, faq_ld(faqs), crumbs_ld([('Home', ''), ('Blue Lagoon transfer', 'blue-lagoon-transfer/')])], og='blue-lagoon', kicker='Private transfer · Blue Lagoon', ctx='a Blue Lagoon transfer')

def tour_page(path, sid, title, seo_title, desc, lead, eyebrow, hero, gallery, sections_html, faqs_keys, crossitems, trip_desc, kicker):
    R = '../' * path.count('/')
    main = sections_html.replace('{R}', R)
    faqs = [f for f in FAQS if any(k in f['q'] for k in faqs_keys)]
    main += section('Questions', faq_html(faqs), 'faq')
    crumbs = [('Home', ''), ('Day tours', 'day-tours/'), (title, path)]
    body = page_hero(R, title, lead, crumbs, eyebrow, hero)
    body += tour_layout(R, sid, title, 'long', main, gallery)
    body += cross(R, crossitems)
    offers = [{"@type": "Offer", "name": "%s, %s" % (l, b), "price": p, "priceCurrency": "EUR"} for rid, l, s, g, d in PRICES.get(sid, []) for b, p in (('1–4 passengers', s), ('5–7 passengers', g))]
    trip = {"@context": "https://schema.org", "@type": "TouristTrip", "name": title, "description": trip_desc, "provider": {"@type": "TravelAgency", "name": "Travel Service Iceland"}}
    if offers: trip["offers"] = offers
    page(path, seo_title, desc, body, ld=[trip, faq_ld(faqs), crumbs_ld(crumbs)], og=hero, kicker=kicker, ctx='the ' + title + ' tour')

def golden_circle():
    S = section('Iceland’s most famous day tour', '<p>Discover the heart of Iceland on a relaxed private day tour combining dramatic landscapes, powerful geology and rich history, all at your own pace. Your day begins with pick-up in Reykjavík; we travel through the countryside to Þingvellir National Park, the Geysir geothermal area and Gullfoss waterfall, with optional stops chosen by you.</p>', 'intro')
    S += section('Highlights', stops([
        ('Þingvellir National Park', ['Walk between the North American and Eurasian tectonic plates at a UNESCO World Heritage Site, where Iceland’s first parliament met in the year 930.', 'Geology, history and culture meet here, showing how Iceland was shaped both by nature and by its people.'], pic('{R}', 'thingvellir', '(max-width: 680px) 100vw, 40vw'), ''),
        ('Geysir geothermal area', ['Strokkur erupts every few minutes, sending hot water high into the air among bubbling mud pools and steam vents.', 'Your guide explains how Iceland uses geothermal energy and why it sits on one of the world’s most active volcanic systems.'], pic('{R}', 'geysir', '(max-width: 680px) 100vw, 40vw'), ''),
        ('Gullfoss waterfall', ['The “Golden Waterfall” plunges dramatically into the rugged Hvítá canyon.', 'Hear how Gullfoss was saved from being dammed and became a symbol of Icelandic environmental pride.'], pic('{R}', 'gullfoss', '(max-width: 680px) 100vw, 40vw'), '')]), 'highlights')
    S += section('Optional stops', stops([
        ('Friðheimar tomato farm (lunch)', ['Lunch inside a geothermal greenhouse where tomatoes grow all year: the famous tomato soup with unlimited refills, fresh bread, and optional drinks and desserts.'], '', 'Lunch is not included and is paid at the restaurant. Let us know in advance so we can reserve.'),
        ('Kerið volcanic crater', ['A 3,000-year-old crater with vivid red rock and a turquoise lake. Walk the rim or go down to the water.'], '', 'Entrance fee not included; paid on site.'),
        ('Secret Lagoon, Flúðir', ['One of Iceland’s oldest natural hot springs, warm all year and surrounded by steam and countryside.'], '', 'Entrance and towels not included; bring swimwear.')]), 'optional')
    S += section('What’s included', checklist(['Private vehicle and professional local driver-guide', 'Flexible itinerary with photo stops', 'Fuel, parking and taxes', 'Door-to-door pick-up and drop-off in Reykjavík']) + '<p class="muted">Duration about 6–8 hours. Available daily; booking in advance is recommended.</p>', 'included')
    S += section('Prices', price_table('golden-circle'), 'prices')
    tour_page('day-tours/golden-circle/', 'golden-circle', 'Golden Circle Private Tour', 'Private Golden Circle Tour from Reykjavík – Þingvellir, Geysir & Gullfoss',
              'Private Golden Circle tour from Reykjavík: Þingvellir, Geysir and Gullfoss at your own pace, optional Friðheimar lunch, Kerið or Secret Lagoon. €620 per vehicle for 1–4.',
              'Þingvellir, Geysir and Gullfoss in your own vehicle with a local driver-guide. About 6–8 hours from Reykjavík.', 'Private day tour · 6–8 hours', 'gullfoss',
              ['gullfoss', 'thingvellir', 'geysir', 'womens-tour-golden-circle', 'vehicle-mercedes-vito'], S, ['per person', 'entrance', 'change the itinerary', 'cancellation', 'weather'],
              [('day-tours/south-coast/', 'south-coast-sunset', 'South Coast', 'Waterfalls, black sand and Vík.', 'Day tour', 'south-coast'), ('experiences/wellness-spa/', 'fontana', 'Fontana & Secret Lagoon', 'Add a geothermal bath to your day.', 'Experiences', None), ('airport-transfers/', 'airport-arrivals', 'Airport transfer', 'Arrive stress-free.', 'Transfer', 'airport-transfer')],
              'Private Golden Circle day tour from Reykjavík visiting Þingvellir National Park, the Geysir geothermal area and Gullfoss waterfall.', 'Private day tour · Golden Circle')

def south_coast():
    S = section('Waterfalls, black beaches and glaciers', '<p>Experience Iceland’s wild southern coastline on a full-day private journey, in the comfort of a private 4x4 with a friendly local guide. We stop at Seljalandsfoss, Skógafoss, Sólheimajökull glacier, Reynisfjara black sand beach and Vík, each at your pace.</p>', 'intro')
    S += section('Highlights', stops([
        ('Seljalandsfoss', ['Walk the path behind the falling water of this waterfall fed by meltwater from Eyjafjallajökull, the volcano that erupted in 2010 and grounded flights across Europe.'], pic('{R}', 'south-coast-sunset', '(max-width: 680px) 100vw, 40vw'), ''),
        ('Skógafoss', ['A thundering 60-metre waterfall where rainbows often appear in the spray, and where legend says a Viking settler hid his treasure.'], '', ''),
        ('Reynisfjara black sand beach', ['Basalt columns, the Reynisdrangar sea stacks and stories of trolls turned to stone at sunrise.'], '', 'This beach has powerful sneaker waves. Your guide explains how to stay safe; always keep well back from the water.'),
        ('Vík', ['Iceland’s southernmost village: local cafés, the church on the hill and a feel for life in one of the country’s most remote communities.'], '', ''),
        ('Sólheimajökull glacier', ['An outlet glacier of Mýrdalsjökull with ancient ice, deep crevasses and layers of volcanic ash, and a clear view of how climate change is reshaping it.'], pic('{R}', 'glacier-ice', '(max-width: 680px) 100vw, 40vw'), '')]), 'highlights')
    S += section('Two ways to do it', '<div class="two-col"><div class="opt-card"><h3>Round trip</h3><p>Reykjavík → South Coast → Reykjavík. About 9–10 hours.</p></div><div class="opt-card"><h3>One way to Vík</h3><p>Ends in Vík or nearby South Coast accommodation, about 7–8 hours. Ideal if you continue to the Glacier Lagoon the next day.</p></div></div>', 'options')
    S += section('What’s included', checklist(['Comfortable private 4x4 vehicle', 'Professional local driver-guide', 'Flexible itinerary with photo and rest stops', 'Pick-up and drop-off in Reykjavík (or drop-off in Vík)']), 'included')
    S += section('Prices', price_table('south-coast'), 'prices')
    tour_page('day-tours/south-coast/', 'south-coast', 'South Coast Private Tour', 'Private South Coast Tour from Reykjavík – Waterfalls, Black Sand Beach & Vík',
              'Private South Coast tour from Reykjavík: Seljalandsfoss, Skógafoss, Reynisfjara black sand beach, Vík and Sólheimajökull glacier. Round trip or one way to Vík, priced per vehicle.',
              'Seljalandsfoss, Skógafoss, Reynisfjara, Vík and a glacier in one unforgettable day, in your own 4x4.', 'Private day tour · 9–10 hours', 'south-coast-sunset',
              ['south-coast-sunset', 'glacier-ice', 'winter-sightseeing', 'northern-lights', 'vehicle-mercedes-vito'], S, ['per person', 'change the itinerary', 'weather', 'cancellation'],
              [('day-tours/glacier-lagoon/', 'glacier-lagoon-sunset', 'Glacier Lagoon next day', 'Continue from Vík to Jökulsárlón.', 'Day tour', 'glacier-lagoon'), ('day-tours/south-coast-glacier-lagoon-2-day/', 'glacier-ice', '2-day journey', 'South Coast and Glacier Lagoon together.', '2 days', None), ('day-tours/golden-circle/', 'gullfoss', 'Golden Circle', 'Iceland’s classic loop.', 'Day tour', 'golden-circle')],
              'Private day tour of Iceland’s South Coast: Seljalandsfoss, Skógafoss, Reynisfjara black sand beach, Vík and Sólheimajökull glacier.', 'Private day tour · South Coast')

def glacier_lagoon():
    S = section('Icebergs, Diamond Beach and ancient ice', '<p>A long but deeply rewarding day. We travel east along the southern coastline, past lava fields and glacial rivers, to spend unhurried time at Jökulsárlón and Diamond Beach. Starting from Vík is the shortest drive; from Reykjavík it is a full 12–14 hour day.</p>', 'intro')
    S += section('Highlights', stops([
        ('Jökulsárlón glacier lagoon', ['Icebergs break from Breiðamerkurjökull and drift towards the sea, some over 1,000 years old and streaked with volcanic ash. The lagoon grows every year, one of the clearest signs of climate change in Iceland.'], pic('{R}', 'glacier-lagoon-sunset', '(max-width: 680px) 100vw, 40vw'), ''),
        ('Diamond Beach', ['Across the road, glacier ice washes back onto the black sand and sparkles like scattered diamonds. It looks different every day.'], '', ''),
        ('Fjallsárlón (time permitting)', ['A smaller, quieter lagoon beneath mountain ridges, with a close view of the glacier face and its crevasses.'], '', ''),
        ('Vík', ['A natural rest stop on the long drive, and a good place to feel how vast Iceland really is.'], '', '')]), 'highlights')
    S += section('Ice cave add-on (seasonal)', '<div class="two-col"><div>' + pic('{R}', 'glacier-ice', '(max-width: 680px) 100vw, 40vw') + '</div><div><p>Add a natural ice cave tour near the lagoon, always with a professional glacier team. Inside, the ice glows deep blue or crystal white.</p>' + checklist(['Seasonal and weather-dependent', 'Cave colour and shape change every season', 'Price on request; booked with the glacier team']) + '</div></div>', 'icecave')
    S += section('What’s included', checklist(['Private vehicle and professional local guide', 'Flexible pace with photo stops', 'Personal storytelling and local insight', 'Pick-up and drop-off in Vík or Reykjavík']), 'included')
    S += section('Prices', price_table('glacier-lagoon') + '<p class="muted">The price depends on where you start: Jökulsárlón is far from Reykjavík, so starting in Vík is the shorter, more cost-effective day.</p>', 'prices')
    tour_page('day-tours/glacier-lagoon/', 'glacier-lagoon', 'Glacier Lagoon Private Tour', 'Private Glacier Lagoon Tour – Jökulsárlón & Diamond Beach from Vík or Reykjavík',
              'Private Glacier Lagoon tour to Jökulsárlón and Diamond Beach from Vík (€640) or Reykjavík (€1,150) per vehicle, with a seasonal ice cave add-on.',
              'Jökulsárlón, Diamond Beach and the quiet of Fjallsárlón, from Vík or as a long day from Reykjavík.', 'Private day tour · from Vík or Reykjavík', 'glacier-lagoon-sunset',
              ['glacier-lagoon-sunset', 'glacier-ice', 'south-coast-sunset', 'northern-lights', 'vehicle-mercedes-vito'], S, ['per person', 'entrance', 'weather', 'cancellation'],
              [('day-tours/south-coast/', 'south-coast-sunset', 'South Coast the day before', 'End in Vík and continue next morning.', 'Day tour', 'south-coast'), ('day-tours/south-coast-glacier-lagoon-2-day/', 'glacier-ice', '2-day journey', 'Less driving, more time.', '2 days', None), ('good-to-know/daylight/', 'northern-lights', 'Daylight by month', 'Plan this long day around the light.', 'Good to know', None)],
              'Private day tour to Jökulsárlón glacier lagoon and Diamond Beach in South Iceland, from Vík or Reykjavík.', 'Private day tour · Glacier Lagoon')

def two_day():
    S = section('Two days, no rushing', '<p>This journey combines Iceland’s most iconic southern landscapes with the Glacier Lagoon region, from waterfalls and black sand beaches to drifting icebergs and, in season, crystal ice caves. Spend the night in Vík or on the South Coast and continue next morning.</p>', 'intro')
    S += section('Day 1: South Coast', checklist(['Seljalandsfoss: walk behind the waterfall', 'Skógafoss: rainbows and Viking legends', 'Reynisfjara black sand beach and basalt columns', 'Vík village', 'Sólheimajökull glacier', 'Overnight in Vík or on the South Coast']), 'day1')
    S += section('Day 2: Glacier Lagoon &amp; ice cave', checklist(['Jökulsárlón glacier lagoon', 'Diamond Beach', 'Fjallsárlón, time permitting', 'Optional seasonal ice cave with a professional glacier team', 'Drive back to Reykjavík']), 'day2')
    S += section('Why two days?', checklist(['Less driving fatigue and a relaxed pace', 'Better light for photography', 'A deeper understanding of the landscapes', 'A natural flow from the South Coast to the Glacier Lagoon']), 'why')
    S += section('Price', '<p>Priced to your plans: dates, number of passengers, where you stay and whether you add an ice cave. Send a request and we’ll reply with a custom price.</p>', 'price')
    tour_page('day-tours/south-coast-glacier-lagoon-2-day/', 'south-coast-glacier-2-day', '2-Day South Coast & Glacier Lagoon', 'Private 2-Day South Coast & Glacier Lagoon Tour from Reykjavík',
              'A private 2-day journey from Reykjavík: South Coast waterfalls and black sand beaches, a night in Vík, then Jökulsárlón, Diamond Beach and a seasonal ice cave. Custom price on request.',
              'Waterfalls and black beaches on day one, icebergs and Diamond Beach on day two, with a night on the South Coast.', 'Private 2-day journey', 'glacier-ice',
              ['glacier-ice', 'glacier-lagoon-sunset', 'south-coast-sunset', 'northern-lights', 'winter-sightseeing'], S, ['per person', 'weather', 'cancellation', 'change the itinerary'],
              [('day-tours/south-coast/', 'south-coast-sunset', 'South Coast day', 'Just day one.', 'Day tour', 'south-coast'), ('day-tours/glacier-lagoon/', 'glacier-lagoon-sunset', 'Glacier Lagoon day', 'Just day two.', 'Day tour', 'glacier-lagoon'), ('vip-custom-trips/', 'vehicle-interior-wide', 'Custom itinerary', 'Longer trips around Iceland.', 'Tailor-made', None)],
              'Private two-day tour of Iceland’s South Coast and the Glacier Lagoon region with an overnight stay in Vík.', 'Private 2-day journey')

def special_page(path, sid, title, seo_title, desc, lead, eyebrow, hero, gallery, sections_html, crossitems, kicker, ctx):
    R = '../' * path.count('/')
    main = sections_html.replace('{R}', R)
    crumbs = [('Home', ''), (title, path)]
    body = page_hero(R, title, lead, crumbs, eyebrow, hero)
    body += tour_layout(R, sid, title, 'long', main, gallery)
    body += cross(R, crossitems)
    page(path, seo_title, desc, body, ld=[{"@context": "https://schema.org", "@type": "TouristTrip", "name": title, "description": desc, "provider": {"@type": "TravelAgency", "name": "Travel Service Iceland"}}, crumbs_ld(crumbs)], og=hero, kicker=kicker, ctx=ctx)

def vip():
    S = section('Luxury, privacy, personal attention', '<p>Our VIP service is for travellers who expect more than transport: solo travellers, couples, families, executives and small private groups. From the moment you arrive, every detail is handled with care, discretion and respect for your time.</p>', 'intro')
    S += section('What VIP includes', checklist(['Private premium vehicles: SUVs, vans or luxury cars', 'Itineraries tailored entirely to your wishes', 'Discreet, professional driver-guides', 'Pick-up from the airport, hotel, private residence or cruise port', 'Custom stops, dining reservations and special access arrangements']), 'incl')
    S += section('Popular VIP journeys', checklist(['Golden Circle in private comfort', 'South Coast with glacier or helicopter add-ons', 'Glacier Lagoon and Diamond Beach', 'Blue Lagoon or Secret Lagoon spa days', 'Private tours for cruise guests', 'Multi-day itineraries across Iceland'], 'star') + '<p class="muted">Special requests are always welcome: if it’s possible, we make it happen. VIP services run all year by advance arrangement.</p>', 'popular')
    S += section('Price', '<p>Every VIP trip is priced to your plans. Tell us your dates, group and ideas and we’ll send a proposal.</p>', 'price')
    special_page('vip-custom-trips/', 'vip-custom', 'VIP & Custom Trips', 'VIP Private Tours & Chauffeur Service in Iceland', 'VIP private tours, chauffeur service and custom itineraries across Iceland in premium vehicles with discreet driver-guides. Priced to your plans.',
                 'High-end, discreet and fully personalised travel across Iceland, from a single day to a full itinerary.', 'Tailor-made', 'vehicle-interior-wide',
                 ['vehicle-interior-wide', 'vehicle-mercedes-vito', 'glacier-lagoon-sunset', 'blue-lagoon', 'founders-hot-spring'], S,
                 [('day-tours/golden-circle/', 'gullfoss', 'Golden Circle', 'The classic, privately.', 'Day tour', 'golden-circle'), ('cruise-ship-service/', 'cruise-port', 'Cruise ship service', 'Excursions timed to your port day.', 'Cruise', None), ('airport-transfers/', 'airport-arrivals', 'Airport transfer', 'Meet & greet at KEF.', 'Transfer', 'airport-transfer')],
                 'VIP & custom trips', 'a VIP or custom trip')

def womens():
    S = section('Guided by a local woman', '<p>Private tours for women, guided all year by a local female guide with many years of experience in women’s tours. She knows all the best places: waterfalls, geothermal baths and quiet spots off the usual routes. We can pick you up at the airport and shape every day around your wishes.</p>', 'intro')
    S += section('Popular tours', checklist(['South: waterfalls from Öxarárfoss to Gullfoss, with Fontana geothermal baths', 'South: waterfalls from Öxarárfoss to Gullfoss, with the Secret Lagoon', 'West: Hraunfossar and Barnafossar waterfalls, with Hvammsvík hot springs', 'West: Hraunfossar and Barnafossar waterfalls, with Krauma geothermal baths', 'Airport and Blue Lagoon transfers, city sightseeing and day tours to your wishes'], 'heart'), 'tours')
    S += section('How it works', '<p>Send us an enquiry with your dates, group size and interests and we’ll plan the tours with you. Pick-up times are arranged around you.</p>', 'how')
    special_page('womens-private-tours/', 'womens-tours', 'Women’s Private Tours', 'Women’s Private Tours in Iceland with a Female Guide', 'Private tours for women in Iceland, guided by an experienced local female guide: waterfalls, geothermal baths and tailor-made days, all year.',
                 'Waterfalls, geothermal baths and hidden places, guided by an experienced local woman. Available all year.', 'All year · female guide', 'womens-tour-sunset',
                 ['womens-tour-sunset', 'womens-tour-group', 'womens-tour-coast', 'womens-tour-golden-circle', 'krauma'], S,
                 [('experiences/wellness-spa/', 'fontana', 'Wellness & spa', 'Fontana, Krauma, Secret Lagoon and more.', 'Experiences', None), ('blue-lagoon-transfer/', 'blue-lagoon', 'Blue Lagoon transfer', 'Relax while your driver waits.', 'Transfer', 'blue-lagoon'), ('day-tours/golden-circle/', 'gullfoss', 'Golden Circle', 'Iceland’s classic day.', 'Day tour', 'golden-circle')],
                 'Women’s private tours · all year', 'a women’s private tour')

def cruise():
    S = section('Iceland on your port day', '<p>Travel Service Iceland has looked after cruise ship passengers for many years. Choose a shorter transfer or a full private day tour, timed around your hours in port.</p>', 'intro')
    S += section('Most popular from the port', checklist(['Golden Circle tour', 'South Coast tour', 'West coast tour', 'Reykjanes peninsula tour', 'Blue Lagoon, both ways'], 'ship') + '<p class="muted">Season: April to October. Private tours for friends and families; contact us and we’ll send the best possible price.</p>', 'popular')
    special_page('cruise-ship-service/', 'cruise-ship', 'Cruise Ship Service', 'Private Shore Excursions in Reykjavík for Cruise Passengers', 'Private shore excursions from the cruise port in Reykjavík: Golden Circle, South Coast, Reykjanes and Blue Lagoon, timed to your port day. April to October.',
                 'Private shore excursions and transfers timed to your hours in port, April to October.', 'April – October', 'cruise-port',
                 ['cruise-port', 'cruise-ship', 'cruise-ships-harbour', 'whale-boat', 'vehicle-mercedes-vito'], S,
                 [('day-tours/golden-circle/', 'gullfoss', 'Golden Circle', 'The most popular port-day tour.', 'Day tour', 'golden-circle'), ('blue-lagoon-transfer/', 'blue-lagoon', 'Blue Lagoon', 'Both ways from the port.', 'Transfer', 'blue-lagoon'), ('experiences/sea-adventure/', 'whale-watching', 'Whale watching', 'From the old harbour.', 'Experiences', None)],
                 'Cruise ship service', 'a cruise ship excursion')

def day_tours():
    R = '../'
    items = [('day-tours/golden-circle/', 'gullfoss', 'Golden Circle', 'Þingvellir, Geysir and Gullfoss at your own pace.', 'Day tour · 6–8 h', 'golden-circle', 'tour'),
             ('day-tours/south-coast/', 'south-coast-sunset', 'South Coast', 'Waterfalls, black sand beaches, Vík and a glacier.', 'Day tour · 9–10 h', 'south-coast', 'tour'),
             ('day-tours/glacier-lagoon/', 'glacier-lagoon-sunset', 'Glacier Lagoon', 'Jökulsárlón and Diamond Beach from Vík or Reykjavík.', 'Day tour', 'glacier-lagoon', 'tour'),
             ('day-tours/south-coast-glacier-lagoon-2-day/', 'glacier-ice', '2-Day South Coast & Glacier Lagoon', 'Two days, one night in Vík, no rushing.', '2 days', None, 'tour multi'),
             ('airport-transfers/', 'airport-arrivals', 'Keflavík airport transfer', 'Meet & greet and flight tracking.', 'Transfer', 'airport-transfer', 'transfer'),
             ('blue-lagoon-transfer/', 'blue-lagoon', 'Blue Lagoon transfer', 'One way or return with waiting.', 'Transfer', 'blue-lagoon', 'transfer'),
             ('vip-custom-trips/', 'vehicle-interior-wide', 'VIP & custom trips', 'Premium vehicles and your own itinerary.', 'Tailor-made', None, 'special'),
             ('womens-private-tours/', 'womens-tour-sunset', 'Women’s private tours', 'Guided by a local woman, all year.', 'All year', None, 'special'),
             ('cruise-ship-service/', 'cruise-port', 'Cruise ship service', 'Excursions timed to your port day.', 'Apr – Oct', None, 'special')]
    chips = '<div class="chips" id="tourFilters" role="group" aria-label="Filter">' + ''.join('<button type="button" class="chip" data-f="%s" aria-pressed="%s">%s</button>' % (f, 'true' if f == 'all' else 'false', n) for f, n in [('all', 'All'), ('tour', 'Day tours'), ('transfer', 'Transfers'), ('special', 'Special journeys')]) + '</div>'
    body = page_hero(R, 'Private day tours and transfers', 'Every trip is private, in your own vehicle with a local driver-guide. Prices are per vehicle for 1–4 or 5–7 passengers.', [('Home', ''), ('Day tours', 'day-tours/')], 'Tours & transfers')
    body += '<section class="section-tight"><div class="container">' + chips + '<div class="grid grid-3" id="tourList">' + ''.join(card(R, h, i, t, d, c, p, k) for h, i, t, d, c, p, k in items) + '</div></div></section>' + cta(R)
    page('day-tours/', 'Private Day Tours from Reykjavík – Golden Circle, South Coast & Glacier Lagoon', 'Private day tours from Reykjavík: Golden Circle, South Coast, Glacier Lagoon, 2-day journeys, VIP, women’s and cruise ship tours. Prices per vehicle.', body,
         ld=crumbs_ld([('Home', ''), ('Day tours', 'day-tours/')]), og='gullfoss', kicker='Private day tours')

EXP = {
 'sea-adventure': ('Sea Adventure', 'Whale watching and boat trips from Reykjavík', 'whale-watching', [
     ('Elding', 'The original whale watching tour from Reykjavík, searching Faxaflói bay for humpbacks, minke whales, dolphins and porpoises.', 'https://elding.is/'),
     ('Special Tours', 'Classic whale watching from the old harbour, minutes from the city centre, all year round.', 'https://specialtours.is/'),
     ('Sea Trips', 'Yacht adventures for family and friends from Reykjavík harbour.', 'https://seatrips.is/'),
     ('Harpa Yachts', 'Private yacht trips around the bay.', 'https://www.harpayachts.is/')], ['whale-breach', 'whale-boat', 'yacht'],
     'Tours depart from the old harbour in Reykjavík. We can take you there and pick you up afterwards.'),
 'wellness-spa': ('Wellness & Spa', 'Geothermal lagoons and spas we can take you to', 'sky-lagoon', [
     ('Blue Lagoon', 'Iceland’s best-known geothermal spa in a lava field near the airport.', 'https://www.bluelagoon.com/'),
     ('Sky Lagoon', 'An oceanside geothermal lagoon about 13 minutes from Reykjavík city centre, built around Icelandic bathing culture.', 'https://www.skylagoon.com/'),
     ('Fontana', 'Geothermal baths, steam rooms and a lake to dip in, right on the Golden Circle at Laugarvatn.', 'https://www.fontana.is/en'),
     ('Secret Lagoon', 'Gamla Laugin in Flúðir, Iceland’s oldest swimming pool (1891), fed by natural hot springs.', 'https://secretlagoon.is/'),
     ('Krauma', 'Several naturally heated pools of 37–41 °C beside Europe’s most powerful hot spring, plus a cold plunge of 5–10 °C.', 'https://www.krauma.is/en'),
     ('Hvammsvík', 'Hot springs by the sea in Hvalfjörður, often combined with our women’s tours in the west.', 'https://hvammsvik.com/')], ['blue-lagoon', 'fontana', 'krauma', 'secret-lagoon'],
     'Entrance tickets are not included in our prices. Book them in advance and we’ll plan the transport around your time slot.'),
 'swimming-pools': ('Swimming Pools', 'Do as the locals do', 'pools-reykjavik', [
     ('Swimming pools in Reykjavík', 'There are 28 pools in the capital area. Sundhöllin on Barónsstígur is less than 15 minutes’ walk from the city centre.', 'https://reykjavik.is/en/swimming-pools'),
     ('Pools map, capital area', 'Find the pool nearest your hotel.', 'https://reykjavik.is/en/swimming-pools-on-a-map'),
     ('Swimming pools across Iceland', 'Almost every town has a pool and hot tubs.', 'https://sundlaugar.is/en/swimming-pools/')], ['pools-iceland', 'pool-countryside'],
     'Iceland has more swimming pools per person than anywhere in the world, and a swim is a great, inexpensive local experience. Shower without swimwear before you go in: it’s the rule.'),
}

def experiences():
    R = '../'
    body = page_hero(R, 'Experiences', 'Things we recommend, and gladly drive you to: whale watching, geothermal spas and Iceland’s swimming pools.', [('Home', ''), ('Experiences', 'experiences/')], 'What to do')
    body += '<section class="section-tight"><div class="container"><div class="grid grid-3">' + ''.join(card(R, 'experiences/%s/' % k, v[2], v[0], v[1], '', None) for k, v in EXP.items()) + '</div></div></section>' + cta(R)
    page('experiences/', 'Things to Do in Iceland – Whale Watching, Spas & Pools', 'Recommended experiences in Iceland: whale watching from Reykjavík, geothermal spas such as Sky Lagoon, Fontana and Krauma, and local swimming pools.', body,
         ld=crumbs_ld([('Home', ''), ('Experiences', 'experiences/')]), og='sky-lagoon', kicker='Experiences')
    for k, (t, sub, hero, partners, gal, note) in EXP.items():
        R = '../../'; path = 'experiences/%s/' % k
        crumbs = [('Home', ''), ('Experiences', 'experiences/'), (t, path)]
        body = page_hero(R, t, sub, crumbs, 'Experiences', hero)
        body += '<section class="section-tight"><div class="container"><p class="lead narrow">%s</p><div class="grid grid-2 partners">%s</div><div class="gallery-strip">%s</div><div class="notice" style="margin-top:1.5rem">%s<span>We are not affiliated with these companies; tickets are booked directly with them. We provide private transport.</span></div></div></section>' % (
            esc(note), ''.join('<a class="partner reveal" href="%s" target="_blank" rel="noopener noreferrer"><h2>%s</h2><p>%s</p><span class="link">Visit website %s</span></a>' % (url, esc(n), esc(d), ic('arrow')) for n, d, url in partners),
            ''.join('<button type="button" data-lightbox="e" data-full="%sassets/img/%s-1600.webp" data-alt="%s" aria-label="Open photo">%s</button>' % (R, g, esc(IMG[g]['alt']), pic(R, g, '(max-width: 680px) 50vw, 25vw')) for g in gal), ic('info'))
        body += cta(R, 'Need a ride there?', 'Tell us where and when and we’ll take you there and back in your own private vehicle.')
        page(path, '%s in Iceland – %s' % (t, sub), '%s: %s' % (sub, note[:120]), body, ld=crumbs_ld(crumbs), og=hero, kicker='Experiences · ' + t, ctx=t.lower())

DAYLIGHT = [('January', '10:54', '16:20', '05:25'), ('February', '09:23', '18:01', '08:38'), ('March', '07:46', '19:28', '11:42'), ('April', '05:56', '21:01', '15:05'),
            ('May', '04:13', '22:37', '18:24'), ('June', '02:57', '23:59', '21:02'), ('July', '03:41', '23:24', '19:43'), ('August', '05:18', '21:43', '16:25'),
            ('September', '06:50', '19:53', '13:03'), ('October', '08:17', '18:07', '09:50'), ('November', '09:56', '16:27', '06:31'), ('December', '11:16', '15:29', '04:13')]

def good_to_know():
    R = '../'
    tips = [('sun', 'Plan around the light', 'Winter days are short, so long trips like the Glacier Lagoon start early. Summer gives almost endless daylight.'),
            ('snow', 'Weather changes fast', 'Check the forecast at vedur.is and road conditions at safetravel.is. We adjust plans for your safety.'),
            ('wave', 'Respect the ocean', 'At Reynisfjara and other black sand beaches, sneaker waves are real. Stay well back from the water.'),
            ('card', 'Paying in Iceland', 'Cards are accepted almost everywhere. We charge in EUR or ISK, by secure card link or on the day for transfers.'),
            ('drop', 'Bring swimwear', 'Lagoons, hot springs and pools are part of daily life. Shower without swimwear before entering: it’s the rule.'),
            ('leaf', 'Leave no trace', 'Stay on paths, never drive off-road and take your litter with you. Iceland’s moss takes decades to recover.')]
    body = page_hero(R, 'Good to know before you go', 'Practical tips from locals to help you plan your days in Iceland.', [('Home', ''), ('Good to know', 'good-to-know/')], 'Plan your trip')
    body += '<section class="section-tight"><div class="container"><div class="grid grid-3">' + ''.join('<div class="feature reveal"><div class="ic">%s</div><h2 class="h3">%s</h2><p>%s</p></div>' % (ic(i), t, d) for i, t, d in tips) + '</div></div></section>'
    body += '<section class="section-tight bg-mist"><div class="container"><div class="grid grid-4">' + ''.join('<a class="feature reveal" href="%s"><div class="ic">%s</div><h2 class="h3">%s</h2><p>%s</p></a>' % (u(R, p), ic(i), t, d) for p, i, t, d in [
        ('good-to-know/daylight/', 'sun', 'Daylight by month', 'Sunrise, sunset and hours of daylight in Reykjavík.'), ('good-to-know/what-to-bring/', 'bag', 'What to bring', 'A simple packing list for tours.'),
        ('good-to-know/faqs/', 'info', 'FAQs', 'Bookings, payments, child seats and more.'), ('good-to-know/useful-websites/', 'link', 'Useful websites', 'Weather, aurora forecast, road safety.')]) + '</div></div></section>' + cta(R)
    page('good-to-know/', 'Iceland Travel Tips from Locals', 'Practical Iceland travel tips from local guides: daylight, weather, beach safety, payments, pools and responsible travel.', body,
         ld=crumbs_ld([('Home', ''), ('Good to know', 'good-to-know/')]), og='winter-sightseeing', kicker='Good to know')
    # daylight
    R = '../../'; path = 'good-to-know/daylight/'
    crumbs = [('Home', ''), ('Good to know', 'good-to-know/'), ('Daylight', path)]
    rows = ''.join('<tr><th scope="row">%s 15</th><td>%s</td><td>%s</td><td><b>%s</b></td><td class="bar-cell"><span class="day-bar" style="--h:%.3f"></span></td></tr>' % (m, a, b, d, (int(d[:2]) * 60 + int(d[3:])) / 1440) for m, a, b, d in DAYLIGHT)
    body = page_hero(R, 'Daylight in Iceland by month', 'Sunrise, sunset and total daylight in Reykjavík on the 15th of each month.', crumbs, 'Good to know')
    body += f'''<section class="section-tight"><div class="container narrow"><div class="daylight-wrap reveal"><table class="price-table daylight"><caption class="sr-only">Daylight in Reykjavík on the 15th of each month</caption><thead><tr><th scope="col">Date</th><th scope="col">Sunrise</th><th scope="col">Sunset</th><th scope="col">Daylight</th><th scope="col"><span class="sr-only">Daylight bar</span></th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="muted small">Times for Reykjavík, prepared by Travel Service Iceland. Days get a little longer further south and shorter in the north. For exact times on your dates see <a class="link" href="https://www.timeanddate.com/sun/iceland/reykjavik" target="_blank" rel="noopener noreferrer">timeanddate.com</a>.</p>
<div class="two-col" style="margin-top:2rem"><div class="feature"><div class="ic">{ic('moon')}</div><h2 class="h3">Winter (Nov–Feb)</h2><p>Short days and long nights: the best time for northern lights. We plan long tours to make the most of the light.</p></div><div class="feature"><div class="ic">{ic('sun')}</div><h2 class="h3">Summer (May–Aug)</h2><p>The midnight sun means light almost around the clock, perfect for late-evening sightseeing.</p></div></div></div></section>''' + cta(R)
    page(path, 'Daylight Hours in Iceland by Month – Sunrise & Sunset', 'Daylight hours in Reykjavík by month: from about 4 hours on 15 December to 21 hours on 15 June, with sunrise and sunset times.', body,
         ld=crumbs_ld(crumbs), og='northern-lights', kicker='Good to know · Daylight')
    # what to bring
    path = 'good-to-know/what-to-bring/'; crumbs = [('Home', ''), ('Good to know', 'good-to-know/'), ('What to bring', path)]
    groups = [('Clothing', ['A warm, waterproof and windproof outer layer', 'Warm layers: thermal top, fleece or wool sweater', 'Hat, gloves and a scarf, even in summer', 'Comfortable waterproof walking shoes with good grip']),
              ('For the lagoons and pools', ['Swimwear', 'A towel (rental is extra at most spas)', 'A waterproof bag for wet things']),
              ('Useful extras', ['Sunglasses: low sun and snow glare', 'A reusable water bottle: tap water is excellent', 'A power bank for your phone and camera', 'Ice cleats in winter for icy paths'])]
    body = page_hero(R, 'What to bring on your tour', 'A simple packing list for private tours and transfers in Iceland, in any season.', crumbs, 'Good to know')
    body += '<section class="section-tight"><div class="container"><div class="grid grid-3">' + ''.join('<div class="feature reveal"><h2 class="h3">%s</h2>%s</div>' % (t, checklist(items)) for t, items in groups) + '</div><div class="notice" style="margin-top:1.5rem">%s<span>Travelling with children? Car seats are free. Tell us their ages when you book. <a class="link" href="%s">Child seats &amp; safety</a></span></div></div></section>' % (ic('baby'), u(R, 'child-seats-safety/')) + cta(R)
    page(path, 'What to Bring on a Tour in Iceland – Packing List', 'What to wear and bring on a private tour in Iceland: waterproof layers, good shoes, swimwear for the lagoons and useful extras for every season.', body, ld=crumbs_ld(crumbs), og='winter-sightseeing', kicker='Good to know · Packing')
    # faqs
    path = 'good-to-know/faqs/'; crumbs = [('Home', ''), ('Good to know', 'good-to-know/'), ('FAQs', path)]
    body = page_hero(R, 'Frequently asked questions', 'Bookings, payments, cancellations, flights, child seats and more.', crumbs, 'Good to know')
    body += '<section class="section-tight"><div class="container narrow">%s<p style="margin-top:2rem" class="muted">Still have a question? <a class="link" href="%s">Contact us</a> or message us on WhatsApp.</p></div></section>' % (faq_html(FAQS), u(R, 'contact/')) + cta(R)
    page(path, 'FAQs – Private Tours & Airport Transfers in Iceland', 'Answers about booking private tours and airport transfers in Iceland: prices per vehicle, payments, cancellation, flight delays, child seats and weather.', body, ld=[faq_ld(FAQS), crumbs_ld(crumbs)], og='vehicle-mercedes-vito', kicker='FAQs')
    # useful websites
    path = 'good-to-know/useful-websites/'; crumbs = [('Home', ''), ('Good to know', 'good-to-know/'), ('Useful websites', path)]
    sites = [('Weather forecast', 'The Icelandic Met Office forecast by area.', 'https://en.vedur.is/weather/forecasts/areas/'), ('Northern lights forecast', 'Cloud cover and aurora activity tonight.', 'https://en.vedur.is/weather/forecasts/aurora/'),
             ('Safetravel', 'Road conditions, alerts and safety advice.', 'https://safetravel.is/'), ('Currency converter', 'Exchange rates for the Icelandic króna.', 'https://www.arionbanki.is/english/'),
             ('Daylight times', 'Exact sunrise and sunset for your dates.', 'https://www.timeanddate.com/sun/iceland/reykjavik'), ('Licensed tour providers', 'The Icelandic Tourist Board’s official list.', 'https://www.ferdamalastofa.is/en/licences-legislation/valid-licences/list-of-day-tour-providers')]
    body = page_hero(R, 'Useful websites', 'Trusted local sources for weather, road safety, aurora and more.', crumbs, 'Good to know')
    body += '<section class="section-tight"><div class="container"><div class="grid grid-3 partners">' + ''.join('<a class="partner reveal" href="%s" target="_blank" rel="noopener noreferrer"><h2>%s</h2><p>%s</p><span class="link">Open %s</span></a>' % (url, esc(n), esc(d), ic('arrow')) for n, d, url in sites) + '</div></div></section>' + cta(R)
    page(path, 'Useful Websites for Travelling in Iceland', 'Useful websites for Iceland travellers: weather and aurora forecasts, Safetravel road conditions, currency rates, daylight times and licensed tour providers.', body, ld=crumbs_ld(crumbs), og='northern-lights', kicker='Good to know · Links')

def reviews():
    R = '../'
    g = REV['google']
    cards = ''.join('<article class="review reveal"><span class="stars" aria-label="%d stars">%s</span><p>“%s”</p><footer>%s%s</footer></article>' % (r['rating'], '★' * r['rating'], esc(r['quote']), esc(r['author']), (' · ' + esc(r['trip'])) if r.get('trip') else '') for r in REV['reviews'])
    body = page_hero(R, 'What our guests say', 'Rated %.1f out of 5 on Google. Read guest reviews there, and share your own trip.' % g['rating'], [('Home', ''), ('Reviews', 'reviews/')], 'Wall of love')
    body += f'''<section class="section-tight"><div class="container"><div class="reviews-top reveal"><div class="big-rating"><b>{g["rating"]:.1f}</b><span class="stars" aria-hidden="true">★★★★★</span><span>{g["count"]} reviews on Google</span></div>
<div><h2>Travelled with us?</h2><p class="muted">Your words help future guests choose with confidence. It takes a minute.</p><div class="btn-row"><a class="btn btn-primary" href="{g["url"]}" target="_blank" rel="noopener noreferrer">Read reviews on Google</a><a class="btn btn-ghost" href="{g["url"]}" target="_blank" rel="noopener noreferrer">Leave a Google review</a></div></div></div>
{('<div class="review-wall">%s</div>' % cards) if cards else ''}</div></section>'''
    body += f'''<section class="section bg-mist"><div class="container split"><div class="split-media reveal">{pic(R, 'womens-tour-group', '(max-width: 820px) 100vw, 50vw')}</div><div class="reveal"><p class="eyebrow">Why guests come back</p><h2>Personal, private and honest</h2>{checklist(['Your own vehicle and driver-guide, never a shared bus', 'One clear price per vehicle, agreed before you travel', 'Flexible stops and a pace that suits you', 'Free child seats and help with luggage', 'Licensed by the Icelandic Tourist Board'])}</div></div></section>''' + cta(R)
    page('reviews/', 'Reviews – Travel Service Iceland', 'Read what guests say about Travel Service Iceland private tours and airport transfers, rated 5.0 on Google, and share your own experience.', body,
         ld=crumbs_ld([('Home', ''), ('Reviews', 'reviews/')]), og='womens-tour-group', kicker='Reviews · 5.0 on Google', ctx='leaving a review')

def about():
    R = '../'
    g = REV['google']
    body = page_hero(R, 'About Travel Service Iceland', 'Your trusted partner for private tours, day trips, airport transfers and unforgettable experiences across Iceland.', [('Home', ''), ('About', 'about/')], 'Two hearts · One dream', 'founders-landscape')
    # welcome + specialities + mission
    spec = [('crown', 'VIP private tours', 'Premium vehicles and discreet, personal service.', 'vip-custom-trips/'),
            ('heart', 'Female-guided experiences', 'Private tours for women, guided by a local woman.', 'womens-private-tours/'),
            ('plane', 'Flexible airport transfers', 'Meet &amp; greet at KEF, at any hour.', 'airport-transfers/'),
            ('flag', 'Custom itineraries', 'For individuals, families and cruise guests.', 'cruise-ship-service/')]
    body += f'''<section class="section"><div class="container about-intro"><div class="reveal"><p class="eyebrow">Welcome</p><h2>Travel with locals who care</h2>
<p class="lead" style="margin-top:1rem">Travel Service Iceland was founded with love by Ruth Nadala and her husband Kristófer Alexandersson. We are proudly licensed by the Icelandic Tourist Board, and every journey with us is built on comfort, kindness and real Icelandic insight.</p>
<blockquote class="mission"><span>Our mission</span>To provide safe, personal and authentic travel experiences led by locals who care.</blockquote></div>
<div class="spec-grid">{''.join('<a class="spec reveal" href="%s"><span class="ic">%s</span><b>%s</b><small>%s</small></a>' % (u(R, h), ic(i), t, d) for i, t, d, h in spec)}</div></div></section>'''
    # fact strip (only facts we can verify)
    body += f'''<section class="about-facts"><div class="container facts-row">
<div class="fact reveal"><b>{LICENCE}</b><span>Icelandic Tourist Board licence</span></div>
<div class="fact reveal"><b>{g["rating"]:.1f}<small>★</small></b><span>Google rating from {g["count"]} reviews</span></div>
<div class="fact reveal"><b>2</b><span>cultures, Kenya &amp; Iceland, one way of caring</span></div>
<div class="fact reveal"><b>365</b><span>days a year: transfers and tours all year round</span></div></div></section>'''
    # our story
    body += f'''<section class="section"><div class="container story"><div class="story-media reveal">{pic(R, 'founders', '(max-width: 820px) 100vw, 45vw')}<div class="float-card"><b>Ruth &amp; Kristófer</b><span>Partners in life and in purpose</span></div></div>
<div class="story-text reveal"><p class="eyebrow">Our story</p><h2>Two hearts. One dream. A journey across Iceland.</h2>
<p class="lead">We are Ruth Nadala Pétursdóttir and Kristófer Alexandersson, the husband-and-wife team behind Travel Service Iceland.</p>
<p>Our story begins across continents. Ruth, born and raised in Kenya, came to Iceland with strength, courage and a dream of building something meaningful. Kristófer, a proud Icelander, grew up surrounded by this land’s powerful beauty and deep-rooted traditions.</p>
<p>When we met, we didn’t just find love, we found a shared vision. We wanted to offer something more than transport or tours. We wanted to create <b>travel with heart</b>, grounded in trust, care and real Icelandic hospitality.</p>
<div class="pillars"><div>{ic('heart')}<b>Kindness</b><span>in every trip</span></div><div>{ic('mountain')}<b>Flexibility</b><span>in every plan</span></div><div>{ic('users')}<b>Respect</b><span>for every guest</span></div></div>
<p>Together we bring two cultures, two perspectives and one deep passion for service. Whether we’re guiding a couple to the Blue Lagoon, picking up a family at Keflavík Airport or leading a private Golden Circle tour, our goal is always the same: <b>to treat every guest like family, with warmth, safety and honesty.</b></p>
<figure class="signature"><blockquote>“Wherever you’re going, we’ll take you there, with care.”</blockquote><figcaption>Ruth &amp; Kristófer · Travel Service Iceland</figcaption></figure></div></div></section>'''
    # team
    body += f'''<section class="section bg-mist"><div class="container">{head('Meet the team', 'Your hosts in Iceland', center=True)}<div class="people people-2">
<article class="person reveal">{pic(R, 'ruth', '(max-width: 680px) 100vw, 40vw')}<div><b>Ruth Nadala Pétursdóttir Alexandersson</b><span>Founder &amp; CEO</span><p class="muted small">Born and raised in Kenya, Ruth came to Iceland with courage and a dream of building something meaningful. She founded Travel Service Iceland to share this land with warmth and care.</p></div></article>
<article class="person reveal">{pic(R, 'kristofer', '(max-width: 680px) 100vw, 40vw')}<div><b>Kristófer Alexandersson</b><span>Co-CEO &amp; Coordinator</span><p class="muted small">A proud Icelander who grew up surrounded by the country’s powerful beauty and traditions, Kristófer coordinates every journey so it runs smoothly.</p></div></article></div></div></section>'''
    # moments
    moments = [('founders-landscape', 'Standing together in the heart of Iceland', 'Not just business partners but a passionate team dedicated to authentic, private and unforgettable travel, guided by local insight, care and a deep love for this land.'),
               ('founders-blue-lagoon', 'Relaxing at the Blue Lagoon', 'A peaceful moment at Iceland’s world-famous lagoon: a reminder of the warmth, connection and serenity we aim to offer every guest.'),
               ('founders-hot-spring', 'Soaking in Iceland’s magic', 'A quiet moment of joy at the geothermal baths, where we bring guests closer to nature, and to each other.'),
               ('founders', 'Founders of Travel Service Iceland', 'Partners in life and in purpose, leading Travel Service Iceland with heart, hospitality and a deep love for this land.')]
    body += f'''<section class="section"><div class="container">{head('Moments', 'Finding inspiration in every turn', 'A few glimpses of the life and land behind every trip we plan.', center=True)}<div class="moments">{''.join('<figure class="moment reveal"><button type="button" data-lightbox="m" data-full="%sassets/img/%s-1600.webp" data-alt="%s" aria-label="Open photo: %s">%s</button><figcaption><b>%s</b><span>%s</span></figcaption></figure>' % (R, n, esc(IMG[n]['alt']), esc(t), pic(R, n, '(max-width: 680px) 100vw, 25vw'), esc(t), esc(d)) for n, t, d in moments)}</div></div></section>'''
    # clients + values
    body += f'''<section class="section bg-indigo"><div class="container split" style="align-items:start"><div class="reveal"><p class="eyebrow">Our clients</p><h2>Trusted by global brands and private travellers alike</h2>
<p style="margin-top:1rem;color:#c3c1e2">We’re proud to have looked after guests from around the world, from international companies to personal, private journeys.</p>
<div class="who">{''.join('<span>%s %s</span>' % (ic(i), t) for i, t in [('users', 'Families'), ('heart', 'Couples'), ('star', 'Solo travellers'), ('crown', 'VIP &amp; executives'), ('ship', 'Cruise guests'), ('card', 'Companies')])}</div></div>
<div class="grid values reveal"><div class="feature dark"><div class="ic">{ic('shield')}</div><h3>Safety first</h3><p>Well-maintained vehicles, trusted drivers and plans that follow the weather.</p></div>
<div class="feature dark"><div class="ic">{ic('mountain')}</div><h3>Local insight</h3><p>Authentic stories, hidden gems and guides who love this land.</p></div>
<div class="feature dark"><div class="ic">{ic('heart')}</div><h3>Comfort &amp; care</h3><p>Flexible, respectful and professional, from first message to drop-off.</p></div></div></div></section>'''
    body += f'''<section class="section-tight"><div class="container">
<div class="licence-row reveal">{pic(R, 'licence-badge', '120px')}<div><h2 class="h3">Licensed and authorised</h2><p class="muted">Travel Service Iceland is an authorised day tour provider licensed by the Icelandic Tourist Board (Ferðamálastofa), licence number <b>{LICENCE}</b>. You can check us on the <a class="link" href="https://www.ferdamalastofa.is/en/licences-legislation/valid-licences/list-of-day-tour-providers" target="_blank" rel="noopener noreferrer">official list of day tour providers</a>.</p></div></div></div></section>''' + cta(R)
    page('about/', 'About Us – Ruth & Kristófer', 'Travel Service Iceland is run by Ruth Nadala Pétursdóttir and Kristófer Alexandersson: a licensed private tour provider in Reykjavík offering tours and transfers with care.', body,
         ld=crumbs_ld([('Home', ''), ('About', 'about/')]), og='founders', kicker='About us')

def book_online():
    R = '../'
    groups = [('Transfers', [('airport-transfer', 'Keflavík airport transfer', 'plane'), ('blue-lagoon', 'Blue Lagoon transfer', 'drop'), ('sky-lagoon', 'Sky Lagoon transfer', 'drop')]),
              ('Day tours', [('golden-circle', 'Golden Circle', 'sun'), ('south-coast', 'South Coast', 'wave'), ('glacier-lagoon', 'Glacier Lagoon', 'snow'), ('south-coast-glacier-2-day', '2-day South Coast & Glacier Lagoon', 'mountain')]),
              ('Special', [('vip-custom', 'VIP & custom trip', 'crown'), ('womens-tours', 'Women’s private tour', 'heart'), ('cruise-ship', 'Cruise ship tour or transfer', 'ship')])]
    svc = ''.join('<fieldset class="svc-group"><legend>%s</legend><div class="svc-grid">%s</div></fieldset>' % (g, ''.join(
        '<label class="svc"><input type="radio" name="service" value="%s"/><span>%s<b>%s</b><small>%s</small></span></label>' % (sid, ic(i), esc(n), ('from <em data-price="%s">€%s</em>' % (sid, '{:,}'.format(from_price(sid)))) if from_price(sid) else 'price on request') for sid, n, i in items)) for g, items in groups)
    wizard = f'''<form class="wizard" data-wizard novalidate aria-label="Booking request">
<div class="hp" aria-hidden="true"><label for="wz-web">Leave this empty</label><input id="wz-web" name="website" tabindex="-1" autocomplete="off"/></div>
<ol class="wz-progress"><li class="is-current"><button type="button" data-goto="0">Trip</button></li><li><button type="button" data-goto="1">When</button></li><li><button type="button" data-goto="2">Pick-up</button></li><li><button type="button" data-goto="3">Your details</button></li></ol>
<section class="wz-step" aria-labelledby="wz1"><h2 id="wz1"><span>1</span>What would you like to book?</h2>{svc}<div data-routes class="routes"></div>
<div class="wz-nav"><span></span><button type="button" class="btn btn-primary" data-next>Next: date &amp; passengers {ic('arrow')}</button></div></section>
<section class="wz-step" aria-labelledby="wz2" hidden><h2 id="wz2"><span>2</span>When, and how many?</h2>
<div class="row-2"><div class="field"><label for="wz-date">Date</label><input id="wz-date" name="date" type="date"/><span class="error">Choose a date (not in the past).</span></div>
<div class="field"><label for="wz-time">Pick-up time</label><select id="wz-time" name="time"></select><span class="error">Choose a pick-up time.</span></div></div>
<div class="field"><span class="label">Passengers</span><div class="stepper stepper-lg"><button type="button" data-pax="-1" aria-label="Fewer passengers">{ic('minus')}</button><output data-pax-out aria-live="polite">2 passengers</output><button type="button" data-pax="1" aria-label="More passengers">{ic('plus')}</button></div><p class="hint" data-band-note></p></div>
<div data-flight hidden><div class="row-2"><div class="field"><label for="wz-flight">Flight number</label><input id="wz-flight" name="flight" autocomplete="off" placeholder="e.g. FI614" inputmode="text"/><span class="error">Check the flight number (for example FI614).</span></div>
<div class="field"><span class="label">Direction</span><div class="opts"><label class="opt"><input type="radio" name="direction" value="arriving" checked/><span>Arriving at KEF</span></label><label class="opt"><input type="radio" name="direction" value="departing"/><span>Departing from KEF</span></label></div></div></div>
<p class="hint">{ic('plane')} We track your flight and adjust the pick-up if it’s delayed.</p></div>
<div class="wz-nav"><button type="button" class="btn btn-ghost" data-prev>Back</button><button type="button" class="btn btn-primary" data-next>Next: pick-up {ic('arrow')}</button></div></section>
<section class="wz-step" aria-labelledby="wz3" hidden><h2 id="wz3"><span>3</span>Pick-up, drop-off and extras</h2>
<div class="field"><label for="wz-pickup">Pick-up place</label><input id="wz-pickup" name="pickup" placeholder="Hotel, address, KEF arrivals or cruise port" autocomplete="off"/><span class="error">Tell us where to pick you up.</span></div>
<div class="field"><label for="wz-dropoff">Drop-off place (optional)</label><input id="wz-dropoff" name="dropoff" placeholder="If different from pick-up" autocomplete="off"/></div>
<div class="row-2"><div class="field"><label for="wz-children">Child seats (free)</label><select id="wz-children" name="children"><option>0</option><option>1</option><option>2</option><option>3</option><option>4</option></select></div>
<div class="field"><label for="wz-ages">Children’s ages (optional)</label><input id="wz-ages" name="childages" placeholder="e.g. 2 and 6"/></div></div>
<div class="field"><label for="wz-extras">Extra stops or requests (optional)</label><textarea id="wz-extras" name="extras" rows="3" placeholder="Friðheimar lunch, Secret Lagoon, extra luggage, a stop at the supermarket…"></textarea></div>
<div class="wz-nav"><button type="button" class="btn btn-ghost" data-prev>Back</button><button type="button" class="btn btn-primary" data-next>Next: your details {ic('arrow')}</button></div></section>
<section class="wz-step" aria-labelledby="wz4" hidden><h2 id="wz4"><span>4</span>Your details</h2>
<div class="row-2"><div class="field"><label for="wz-name">Full name</label><input id="wz-name" name="name" autocomplete="name"/><span class="error">Please enter your name.</span></div>
<div class="field"><label for="wz-email">Email</label><input id="wz-email" name="email" type="email" autocomplete="email"/><span class="error">Please enter a valid email.</span></div></div>
<div class="field"><label for="wz-phone">Phone / WhatsApp (with country code)</label><input id="wz-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" placeholder="+44 7700 900123"/><span class="error">Please enter your phone number.</span></div>
<div class="field"><span class="label">How should we reply?</span><div class="opts"><label class="opt"><input type="radio" name="channel" value="WhatsApp" checked/><span>WhatsApp</span></label><label class="opt"><input type="radio" name="channel" value="Email"/><span>Email</span></label><label class="opt"><input type="radio" name="channel" value="Phone call"/><span>Phone call</span></label></div></div>
<label class="check field"><input type="checkbox" name="consent"/> <span>I agree that Travel Service Iceland may use these details to reply and arrange my trip. See the <a class="link" href="{u(R, 'privacy/')}">privacy notice</a> and <a class="link" href="{u(R, 'cancellation-refunds/')}">cancellation policy</a>.</span><span class="error">Please accept so we can reply.</span></label>
<div class="wz-nav"><button type="button" class="btn btn-ghost" data-prev>Back</button><button type="submit" class="btn btn-gold">{ic('wa')} Send booking request</button></div>
<p class="privacy-note">Sending opens WhatsApp with your request ready; email is offered as a fallback. Nothing is charged now.</p></section>
</form><div class="success" data-wizard-success hidden aria-live="polite"></div>'''
    summary = f'''<aside class="book-summary"><div class="sum-card" data-summary aria-live="polite"><div class="sum-top"><h2>Your trip</h2><div class="seg" role="group" aria-label="Currency"><button type="button" data-cur="EUR" aria-pressed="true">EUR</button><button type="button" data-cur="ISK" aria-pressed="false">ISK</button></div></div><div data-sum-body></div>
<div class="sum-pay">{ic('card')}<span>Pay by Visa or Mastercard through a secure link, or cash/card on the day for transfers.</span></div></div></aside>'''
    body = page_hero(R, 'Book online', 'Choose your trip and see the price instantly. Send the request and we’ll confirm availability and send a secure payment link.', [('Home', ''), ('Book online', 'book-online/')], 'Private tours & transfers')
    body += f'<section class="section-tight" id="wizard"><div class="container book-layout"><div>{wizard}</div>{summary}</div></section><div class="mobile-book"><div><small>Your price</small><b data-mobile-total>—</b></div><a class="btn btn-primary" href="#wizard">Continue</a></div>'
    page('book-online/', 'Book a Private Tour or Airport Transfer in Iceland', 'Book a private tour or Keflavík airport transfer online: choose your trip, date, time and passengers, see the price instantly and send your request.', body,
         ld=crumbs_ld([('Home', ''), ('Book online', 'book-online/')]), og='vehicle-mercedes-vito', kicker='Book online', ctx='booking a tour or transfer')

def contact():
    R = '../'
    form = f'''<form class="form" data-form="contact" novalidate><div class="hp" aria-hidden="true"><label for="c-web">Leave this empty</label><input id="c-web" name="website" tabindex="-1" autocomplete="off"/></div>
<div class="row-2"><div class="field"><label for="c-name">Name</label><input id="c-name" data-label="Name" data-required autocomplete="name"/><span class="error">Please enter your name.</span></div>
<div class="field"><label for="c-email">Email</label><input id="c-email" type="email" data-label="Email" data-required autocomplete="email"/><span class="error">Please enter a valid email.</span></div></div>
<div class="row-2"><div class="field"><label for="c-phone">Phone / WhatsApp (optional)</label><input id="c-phone" type="tel" data-label="Phone" autocomplete="tel"/></div>
<div class="field"><label for="c-topic">About</label><select id="c-topic" data-label="Topic"><option>Airport transfer</option><option>Day tour</option><option>VIP or custom trip</option><option>Women’s private tour</option><option>Cruise ship service</option><option>Something else</option></select></div></div>
<div class="field"><label for="c-msg">Message</label><textarea id="c-msg" data-label="Message" data-required rows="5" placeholder="For airport pick-ups please include the date, flight number, number of passengers and children’s ages."></textarea><span class="error">Please write a short message.</span></div>
<button class="btn btn-primary btn-block" type="submit">{ic('wa')} Send message</button><p class="privacy-note">We only use your details to reply. Sending opens WhatsApp with your message ready; email is offered as a fallback. <a href="{u(R, 'privacy/')}">Privacy</a>.</p></form><div class="success" data-form-success hidden></div>'''
    body = page_hero(R, 'Contact us', 'We’re here to help you plan a smooth journey through Iceland. We reply quickly, on WhatsApp, by phone or by email.', [('Home', ''), ('Contact', 'contact/')], 'Get in touch')
    body += f'''<section class="section"><div class="container split" style="align-items:start"><div>
<p class="eyebrow">Talk to us directly</p><h2 class="h3" style="margin:.4rem 0 1.2rem;font-size:1.5rem">Ruth and Kristófer are one message away</h2>
<div class="cc-grid">
<a class="cc cc-wa reveal" href="{wa('Hello Ruth, I’d like to ask about a tour or transfer.')}" target="_blank" rel="noopener noreferrer"><span class="cc-ic">{ic('wa')}</span><span class="cc-txt"><small>Phone &amp; WhatsApp · fastest reply</small><b>{PHONE}</b><em>Chat on WhatsApp {ic('arrow')}</em></span></a>
<a class="cc reveal" href="tel:+3548487016"><span class="cc-ic">{ic('phone')}</span><span class="cc-txt"><small>Mobile</small><b>{MOBILE}</b><em>Call now {ic('arrow')}</em></span></a>
<a class="cc reveal" href="mailto:{EMAIL}"><span class="cc-ic">{ic('mail')}</span><span class="cc-txt"><small>Email</small><b>{EMAIL}</b><em>Write to us {ic('arrow')}</em></span></a>
<div class="cc cc-wide reveal"><span class="cc-ic">{ic('pin')}</span><span class="cc-txt"><small>Based in</small><b>Reykjavík, Iceland</b></span><span class="cc-tags"><span>{ic('clock')} Daily, all year</span><span>{ic('shield')} Licence {LICENCE}</span></span></div>
</div>
<div class="map-frame" style="margin-top:2rem"><iframe title="Map of Reykjavík" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Reykjav%C3%ADk%2C%20Iceland&amp;output=embed"></iframe></div></div>
<div class="book-step"><h2 class="h3" style="margin-bottom:1rem">Send a message</h2>{form}</div></div></section>'''
    page('contact/', 'Contact Travel Service Iceland', 'Contact Travel Service Iceland in Reykjavík: WhatsApp +354 88 33 777, mobile +354 848 7016 or email info@travelservice.is.', body,
         ld=[{"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact Travel Service Iceland"}, crumbs_ld([('Home', ''), ('Contact', 'contact/')])], og='vehicle-mercedes-vito', kicker='Contact')

def legal():
    R = '../'
    pages = {
     'terms/': ('Terms and conditions', 'Booking terms for private tours and transfers with Travel Service Iceland.', f'''<p>Travel Service Iceland provides private transportation and guided travel services in Iceland, including airport transfers and private tours. Licence number {LICENCE}, Icelandic Tourist Board.</p>
<h2>Bookings</h2><p>Bookings can be made through our website, email, phone or messaging services. A booking is confirmed when we confirm the date, time and pick-up in writing. Payment may be requested in advance through a secure payment link.</p>
<h2>Prices</h2><p>Prices are per vehicle, not per person, for 1–4 or 5–7 passengers, and include the private vehicle, a professional driver-guide, fuel, parking and taxes. Entrance fees, activities and meals are not included unless stated.</p>
<h2>Payment</h2><p>Payments may be processed in ISK or EUR depending on the agreement with the customer. We accept major credit and debit cards including Visa and Mastercard. Transfers can also be paid by cash or card on the day.</p>
<h2>Cancellations</h2><p>See our <a href="{u(R, 'cancellation-refunds/')}">cancellation and refund policy</a>.</p>
<h2>Changes to bookings</h2><p>We will do our best to accommodate changes requested in advance. All changes are subject to availability and may incur additional costs depending on the request.</p>
<h2>Service delivery</h2><p>The booked transportation or tour is delivered on the agreed date and time as stated in your booking confirmation.</p>
<h2>Force majeure</h2><p>Travel Service Iceland is not responsible for delays or cancellations caused by weather, road closures or other circumstances beyond our control. If conditions are unsafe we will contact you to change the date or route.</p>'''),
     'cancellation-refunds/': ('Cancellation and refunds', 'Free cancellation up to 24 hours before transfers and 5 days before full-day tours.', f'''<div class="grid grid-2"><div class="feature"><div class="ic">{ic('plane')}</div><h2 class="h3">Transfers and short services</h2><p>Airport transfers, Blue Lagoon and Reykjavík-area services.</p>{checklist(['Full refund if you cancel up to 24 hours before the service', 'Cancellations less than 24 hours before may not be refundable'])}</div>
<div class="feature"><div class="ic">{ic('mountain')}</div><h2 class="h3">Full-day and long-distance tours</h2><p>Golden Circle, South Coast, Glacier Lagoon (Vatnajökull National Park) and other private day tours.</p>{checklist(['Full refund if you cancel up to 5 days before the tour', 'Cancellations less than 5 days before are non-refundable'])}</div></div>
<p style="margin-top:1.5rem">Long tours need advance planning: scheduling qualified drivers, organising long-distance travel and monitoring the weather. That is why the notice period is longer.</p>
<h2>How to cancel</h2><p>Message us on WhatsApp at {PHONE} or email <a href="mailto:{EMAIL}">{EMAIL}</a> with your name and booking date. Refunds go back to the card you paid with.</p>
<h2>Weather and road closures</h2><p>If we have to cancel for safety reasons we will offer a new date or route. We are not responsible for delays or cancellations caused by weather, road closures or other circumstances beyond our control.</p>'''),
     'child-seats-safety/': ('Child seats and safety', 'Free child seats and how we keep every journey safe.', f'''<div class="split" style="align-items:start"><div>{pic(R, 'child-seats', '(max-width: 820px) 100vw, 40vw')}</div><div>
<h2>Free child seats</h2><p>Child car seats and boosters are free. Tell us your children’s ages when you book so we bring the right seat for each child.</p>
<h2>Safe vehicles and drivers</h2>{checklist(['Clean, modern, well-maintained vehicles', '4x4 for South Coast routes', 'Experienced, licensed local drivers', 'Seat belts for every passenger'])}
<h2>Weather first</h2><p>Icelandic weather changes fast. We check forecasts and road conditions on <a href="https://safetravel.is/" target="_blank" rel="noopener noreferrer">safetravel.is</a> and <a href="https://en.vedur.is/" target="_blank" rel="noopener noreferrer">vedur.is</a> and will change the route or date if conditions are unsafe.</p>
<h2>On the beaches</h2><p>At Reynisfjara and other black sand beaches, sneaker waves can come far up the sand without warning. Stay well back from the water and follow your guide’s advice.</p></div></div>'''),
     'privacy/': ('Privacy notice', 'How Travel Service Iceland handles your personal information.', f'''<p>Travel Service Iceland respects your privacy and is committed to protecting your personal information.</p>
<h2>What we collect</h2><p>Only what we need to arrange your trip: your name, contact details, booking details such as dates, pick-up places, flight number and number of passengers, and children’s ages if you request child seats.</p>
<h2>How the forms work</h2><p>Our forms open WhatsApp or your email app with your message ready to send. Your details reach us only when you press send. WhatsApp and email providers handle messages under their own privacy policies.</p>
<h2>Payments</h2><p>Payment information is processed securely by certified payment providers and is never stored on our servers.</p>
<h2>Sharing</h2><p>We never sell your information. We share it only when necessary to deliver your booking (for example with an ice cave operator you asked us to book) or to comply with the law.</p>
<h2>Your rights</h2><p>You can ask us to see, correct or delete your personal data at any time. Contact <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>This website</h2><p>We do not use advertising or tracking cookies. Your currency choice (EUR or ISK) is stored in your browser only. Maps are provided by Google when you view a map.</p>'''),
    }
    for path, (title, desc, html_) in pages.items():
        crumbs = [('Home', ''), (title, path)]
        body = page_hero(R, title, desc, crumbs, 'Good to know') + '<section class="section-tight"><div class="container narrow prose">%s</div></section>' % html_
        page(path, title, desc, body, ld=crumbs_ld(crumbs), og='vehicle-mercedes-vito', kicker=title)

def not_found():
    body = '<section class="section nf"><div class="container"><p class="big">404</p><h1 class="h2">This road is closed</h1><p class="lead" style="margin:1rem auto 2rem;max-width:520px">The page you were looking for doesn’t exist. Try one of these instead.</p><div class="hero-actions" style="justify-content:center"><a class="btn btn-primary" href="../index.html">Home</a><a class="btn btn-ghost" href="../day-tours/index.html">Day tours</a><a class="btn btn-ghost" href="../book-online/index.html">Book online</a></div></div></section>'
    page('404/', 'Page not found', 'The page you were looking for could not be found.', body, noindex=True, kicker='Travel Service Iceland')
    p = os.path.join(OUT, '404/index.html')
    s = open(p, encoding='utf-8').read().replace('data-root="../"', 'data-root="/"').replace('"../', '"/')
    open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(s)
    os.remove(p); os.rmdir(os.path.join(OUT, '404'))

OLD = [('/copy-of-email-us', '/airport-transfers/'), ('/bookatransfer', '/airport-transfers/'), ('/bluelagoon', '/blue-lagoon-transfer/'), ('/goldencircletour', '/day-tours/golden-circle/'),
       ('/copy-of-golden-circle-tour', '/day-tours/south-coast/'), ('/womensprivatetours', '/womens-private-tours/'), ('/cruiseshipservice', '/cruise-ship-service/'), ('/seaadventure', '/experiences/sea-adventure/'),
       ('/wellnessandspa', '/experiences/wellness-spa/'), ('/swimmingpools', '/experiences/swimming-pools/'), ('/usefulwebsites', '/good-to-know/useful-websites/'), ('/daylightsiniceland', '/good-to-know/daylight/'),
       ('/travelqoutes', '/good-to-know/'), ('/emailus', '/contact/'), ('/book-online', '/book-online/'), ('/solar-eclipse-iceland-2026', '/day-tours/'), ('/terms-and-conditions', '/terms/'),
       ('/privacy-policy', '/privacy/'), ('/about-1', '/about/'), ('/about-1-1', '/vip-custom-trips/'), ('/about-4', '/about/'), ('/about-5', '/reviews/'), ('/forum', '/'), ('/members', '/'), ('/cart-page', '/')]
def redirects():
    json.dump([{"old": o, "new": n, "status": 301} for o, n in OLD], open(os.path.join(OUT, 'redirects.json'), 'w'), indent=2)
    real = [(o, n) for o, n in OLD if o.strip('/') != n.strip('/')]
    open(os.path.join(OUT, '_redirects'), 'w').write('# Netlify: redirects from the old Wix site\n' + ''.join('%s  %s  301\n' % x for x in real))
    open(os.path.join(OUT, '.htaccess'), 'w').write('# Apache: redirects from the old Wix site, custom 404 and security headers\nErrorDocument 404 /404.html\nRewriteEngine On\n' +
        ''.join('RewriteRule ^%s/?$ %s [R=301,L]\n' % (o.strip('/'), n) for o, n in real) +
        '\n<IfModule mod_headers.c>\nHeader set X-Content-Type-Options "nosniff"\nHeader set Referrer-Policy "strict-origin-when-cross-origin"\nHeader set X-Frame-Options "SAMEORIGIN"\nHeader set Permissions-Policy "camera=(), microphone=(), geolocation=()"\n</IfModule>\n')
    for o, n in real:
        d = os.path.join(OUT, o.strip('/')); os.makedirs(d, exist_ok=True)
        rel = '../' + (n.strip('/') + '/' if n != '/' else '') + 'index.html'
        open(os.path.join(d, 'index.html'), 'w').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/><title>This page has moved</title><meta name="robots" content="noindex"/><link rel="canonical" href="%s%s"/><meta http-equiv="refresh" content="0; url=%s"/></head><body><p>This page has moved. <a href="%s">Continue to the new page</a>.</p></body></html>' % (SITE, n, rel, rel))

def sitemap():
    urls = []
    for dp, dn, fn in os.walk(OUT):
        rel = os.path.relpath(dp, OUT)
        if rel.split('/')[0] in ('assets', 'docs', 'tools', 'content_export', 'data', 'dist') or 'index.html' not in fn:
            continue
        if 'noindex' in open(os.path.join(dp, 'index.html'), encoding='utf-8').read():
            continue
        urls.append('' if rel == '.' else rel + '/')
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('  <url><loc>%s/%s</loc></url>\n' % (SITE, x) for x in sorted(urls)) + '</urlset>\n')
    open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % SITE)

def og_images():
    from PIL import Image, ImageDraw, ImageFont
    def font(n, size, var):
        f = ImageFont.truetype(os.path.join(HERE, 'fonts', n), size)
        try: f.set_variation_by_name(var)
        except Exception: pass
        return f
    os.makedirs(os.path.join(OUT, 'assets/og'), exist_ok=True)
    logo = Image.open(os.path.join(OUT, 'assets/img/logo.png')).convert('RGBA'); logo.thumbnail((70, 96))
    for name, imgn, kicker, title in OG_JOBS:
        W, H = 1200, 630
        bg = Image.open(os.path.join(OUT, 'assets/img/%s-1200.jpg' % imgn)).convert('RGB')
        r = max(W / bg.width, H / bg.height); bg = bg.resize((int(bg.width * r) + 1, int(bg.height * r) + 1))
        bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
        ov = Image.new('RGBA', (W, H)); px = ov.load()
        for x in range(W):
            a = int(232 - 175 * (x / W) ** 1.1)
            for y in range(H):
                px[x, y] = (20, 19, 50, min(240, a + int(25 * y / H)))
        im = Image.alpha_composite(bg.convert('RGBA'), ov); d = ImageDraw.Draw(im)
        tile = Image.new('RGBA', (logo.width + 24, logo.height + 20), (255, 255, 255, 255)); im.paste(tile, (64, 52)); im.paste(logo, (76, 62), logo)
        d.text((64 + tile.width + 20, 70), 'Travel Service Iceland', font=font('Sora.ttf', 30, 'SemiBold'), fill=(255, 255, 255))
        d.text((64 + tile.width + 20, 112), 'Private tours · Airport transfers', font=font('Inter.ttf', 22, 'Medium'), fill=(255, 199, 154))
        y = 250
        d.rectangle([64, y + 12, 104, y + 14], fill=(217, 98, 43)); d.text((120, y), kicker.upper(), font=font('Inter.ttf', 21, 'Bold'), fill=(255, 199, 154)); y += 50
        size = 58
        while True:
            tf = font('Sora.ttf', size, 'Bold'); words, lines, cur = title.split(), [], ''
            for w_ in words:
                t = (cur + ' ' + w_).strip()
                if d.textlength(t, font=tf) <= 780: cur = t
                else: lines.append(cur); cur = w_
            lines.append(cur)
            if len(lines) <= 3 or size <= 40: break
            size -= 4
        for ln in lines[:3]:
            d.text((64, y), ln, font=tf, fill=(255, 255, 255)); y += int(size * 1.18)
        d.text((64, H - 66), 'Licensed by the Icelandic Tourist Board · Licence %s' % LICENCE, font=font('Inter.ttf', 20, 'Medium'), fill=(214, 212, 240))
        im.convert('RGB').save(os.path.join(OUT, 'assets/og', name), 'JPEG', quality=84, optimize=True, progressive=True)

if __name__ == '__main__':
    home(); airport(); blue_lagoon(); day_tours(); golden_circle(); south_coast(); glacier_lagoon(); two_day(); vip(); womens(); cruise()
    experiences(); good_to_know(); reviews(); about(); book_online(); contact(); legal(); not_found(); redirects(); sitemap(); og_images()
    os.makedirs(os.path.join(HERE, 'partials'), exist_ok=True)
    for n, h in (('header', header('{{ROOT}}', None)), ('footer', footer('{{ROOT}}')), ('overlays', overlays())):
        open(os.path.join(HERE, 'partials', n + '.html'), 'w', encoding='utf-8').write(h + '\n')
    print('pages:', len(OG_JOBS))
