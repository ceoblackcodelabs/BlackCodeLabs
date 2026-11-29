"""Shared building blocks for the industry (niche) articles."""
from urllib.parse import quote

CATEGORY_BY_SERVICE = {
    "ai-erp": "Enterprise Solutions",
    "website-revamp": "Web Development",
    "lead-automation": "Business & Strategy",
    "system-integration": "API Engineering",
    "seo": "SEO & Marketing",
    "mobile-app": "Mobile Development",
    "cybersecurity": "Security & Bug Bounty",
    "digital-marketing": "SEO & Marketing",
}

_BTN = ("display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:.15rem;"
        "min-height:64px;padding:.8rem 1rem;border-radius:10px;text-decoration:none;line-height:1.25;")


def _btn(href, label, detail, style, extra=""):
    return (f'<a href="{href}"{extra} style="{_BTN}{style}"><span style="font-weight:700;font-size:1rem">{label}</span>'
            f'<span style="font-size:.82rem;opacity:.85">{detail}</span></a>')


def cta(title, sub, wa_text):
    # [[...]] tokens are filled in from admin → Site settings when the post is shown (Blogs filter `site_tokens`).
    wa = "https://wa.me/[[WA]]?text=" + quote(wa_text)
    return ('<div style="margin:2rem 0;padding:1.6rem;border:1px solid rgba(255,255,255,.1);border-top:3px solid #c0392b;'
            'border-radius:12px;background:rgba(255,255,255,.03)">'
            f'<p style="margin:0 0 .3rem;font-size:1.2rem;font-weight:700;color:#fff;line-height:1.3">{title}</p>'
            f'<p style="margin:0 0 1.2rem;color:#a9a9a4">{sub}</p>'
            '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:.75rem">'
            + _btn(wa, "WhatsApp us", "[[WA_DISPLAY]]", "background:#1fb85a;color:#04210f;", ' target="_blank" rel="noopener"')
            + _btn("/contact/", "Book a free demo", "20 minutes, no cost", "background:#c0392b;color:#fff;")
            + _btn("tel:[[TEL]]", "Call us", "[[TEL_DISPLAY]]",
                   "background:transparent;color:#fff;border:1px solid rgba(255,255,255,.3);")
            + "</div></div>")


def hub(slug, name):
    from Home.niches import NICHE_BY_SLUG
    return (f'<p><strong>Want the full picture?</strong> <a href="/industries/{slug}/">See everything we build for '
            f'{NICHE_BY_SLUG[slug]["audience"]} →</a></p>')


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


# How each industry talks, so the FAQ answers read naturally per niche.
VOCAB = {
    "real-estate": {"biz": "agency", "bizs": "agencies", "items": "listings", "people": "buyers and tenants", "team": "agents",
                    "tool": "property portal or CRM", "deal": "a sale or letting"},
    "tourism": {"biz": "tour company", "bizs": "tour companies", "items": "packages and rates", "people": "travellers", "team": "reservations team",
                "tool": "booking system", "deal": "a confirmed booking"},
    "car-dealers": {"biz": "dealership", "bizs": "dealerships", "items": "stock list", "people": "buyers", "team": "salespeople",
                    "tool": "stock system or spreadsheet", "deal": "a car sold"},
    "insurance": {"biz": "agency", "bizs": "agencies", "items": "products and underwriters", "people": "clients", "team": "agents",
                  "tool": "CRM or underwriter portals", "deal": "a policy bound"},
    "schools": {"biz": "school", "bizs": "schools", "items": "fees, classes and timetables", "people": "parents and students",
                "team": "admissions and office staff", "tool": "school management system", "deal": "an admission"},
    "logistics": {"biz": "logistics company", "bizs": "logistics companies", "items": "rates, routes and fleet",
                  "people": "customers", "team": "dispatch team", "tool": "dispatch or fleet system", "deal": "a booked job"},
    "healthcare": {"biz": "clinic", "bizs": "clinics", "items": "services, doctors and schedules", "people": "patients",
                   "team": "front desk", "tool": "patient management system", "deal": "a booked appointment"},
    "retail": {"biz": "shop", "bizs": "shops", "items": "products and stock", "people": "customers", "team": "sales team",
               "tool": "POS or online store", "deal": "a sale"},
    "law-firms": {"biz": "law firm", "bizs": "law firms", "items": "practice areas, fees and matters", "people": "clients",
                  "team": "advocates and clerks", "tool": "practice management system", "deal": "a new instruction"},
    "other": {"biz": "business", "bizs": "businesses", "items": "products and services", "people": "customers", "team": "team",
              "tool": "current software", "deal": "a sale"},
}


def _faq(niche, service):
    v = VOCAB[niche]
    qa = {
        "ai-erp": [
            ("How long does it take to set up?",
             f"Most {v['bizs']} are live within a few weeks. We map your process, load your {v['items']} and team, "
             f"connect your channels and train your {v['team']} before go-live."),
            (f"Can it work with our {v['tool']}?",
             f"Usually, yes. We can connect your {v['tool']} so nothing is retyped, or move your data across if you "
             "would rather run everything in one place."),
            ("What does it cost?",
             "There is a one-time fee to build and set it up for you, then a monthly fee that covers the AI, hosting, "
             "security and support. We give you a fixed quote after a short free demo."),
        ],
        "website-revamp": [
            ("How long does a revamp take?",
             f"Most revamps take two to six weeks, depending on how many pages and {v['items']} you have."),
            ("Will we lose our Google rankings?",
             "No. We keep your existing addresses or redirect them properly, so the ranking you have earned carries over "
             "and usually improves with a faster site."),
            ("Can we update it ourselves?",
             f"Yes. You get a simple admin area to update {v['items']}, photos and text without calling a developer."),
        ],
        "lead-automation": [
            ("Will it sound like a robot?",
             f"No. It writes in your tone, uses your approved answers and keeps messages short and human. Your "
             f"{v['team']} can step into any conversation at any time."),
            ("What if it doesn't know the answer?",
             f"It hands the conversation to a person instead of guessing. It never invents prices or promises to "
             f"{v['people']}."),
            ("Does it work with our WhatsApp number?",
             "Yes. We connect your WhatsApp Business number through Meta's official platform, plus email, Instagram "
             "and Facebook if you use them."),
        ],
        "system-integration": [
            ("What if our system has no API?",
             "We can often work with exports, shared spreadsheets or scheduled files. We tell you honestly what is "
             "possible before you commit."),
            ("Is our data safe?",
             f"Yes. Connections are encrypted, access is limited to what each step needs, and your {v['people']}' data "
             "is handled in line with the Kenya Data Protection Act, 2019."),
            ("How long does it take?",
             "A single connection can take days. A full integration across several systems usually takes a few weeks."),
        ],
        "seo": [
            ("How long does SEO take to work?",
             f"Technical fixes and local listings can help within weeks. Ranking for competitive searches usually takes "
             f"three to six months of steady work. We report progress every month so you can see the trend."),
            ("Do you guarantee first place on Google?",
             "No honest agency can, because Google decides rankings. We guarantee the work: technical health, useful "
             f"content for {v['people']}, local listings and clear monthly reporting."),
            ("Will SEO work for a small or local business?",
             f"Yes. Local SEO is often the best return for {v['bizs']}, because people search for what they need near them."),
        ],
        "mobile-app": [
            ("Do we need an app or just a better website?",
             f"Many {v['bizs']} only need a fast website. An app makes sense when {v['people']} use you often, need "
             "notifications, or would benefit from bookings, payments or loyalty in their pocket. We tell you honestly which fits."),
            ("Will it work on both Android and iPhone?",
             "Yes. We build one app that runs on both, and publish it to Google Play and the App Store."),
            ("How long does an app take?",
             "A focused first version usually takes eight to sixteen weeks, then we add features based on how people use it."),
        ],
        "cybersecurity": [
            ("We are small. Are we really a target?",
             "Yes. Most attacks are automated and look for any weak website, password or system, whatever the size of the business."),
            ("What does the Data Protection Act require from us?",
             f"In short: collect only what you need, keep {v['people']}' data secure, use it fairly, and respond to "
             "requests about it. Some businesses must also register with the Office of the Data Protection Commissioner. "
             "We help you put practical measures in place, alongside your legal adviser."),
            ("What happens if we are hacked?",
             "With backups, monitoring and a response plan, recovery is fast. We set these up before anything happens."),
        ],
        "digital-marketing": [
            ("Which social media platforms should we use?",
             f"The ones your {v['people']} actually use. For most Kenyan {v['bizs']} that means WhatsApp, Facebook, "
             "Instagram and TikTok, with LinkedIn for business customers."),
            ("How do we know if the marketing is working?",
             "Every campaign is tracked to enquiries and sales in your system, so you see cost per lead and cost per "
             "customer, not just likes."),
            ("Do we need a big budget?",
             "No. We start with a budget you are comfortable with, measure what works, and grow spending only where it pays."),
        ],
    }[service]
    return "<h2>Questions we get asked</h2>" + "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in qa)


def post(niche, service, slug, title, excerpt, minutes, *parts):
    parts = list(parts)
    tail = [parts.pop()] if parts and parts[-1].startswith("<p><strong>Want the full picture") else []
    body = "".join(parts) + _faq(niche, service) + "".join(tail)
    return {"niche": niche, "service": service, "slug": slug, "title": title, "excerpt": excerpt,
            "category": CATEGORY_BY_SERVICE[service], "read_minutes": minutes, "body": body}


def reading_minutes(html):
    import re
    words = len(re.sub(r"<[^>]+>", " ", html).split())
    return max(2, round(words / 200))
