"""Builds the SEO, mobile app, cybersecurity and digital marketing articles for every industry."""
from Home.niches import NICHE_BY_SLUG

from .extra_cyber_mkt import CYBER, MKT
from .extra_seo_app import APP, SEO
from .kit import VOCAB, cta, hub, post, ul

PREFIX = {"real-estate": "real-estate", "tourism": "tour-operator", "car-dealers": "car-dealer",
          "insurance": "insurance-agency", "schools": "school", "logistics": "logistics", "healthcare": "clinic",
          "retail": "retail", "law-firms": "law-firm", "other": "sme"}

SUFFIX = {"seo": "seo-kenya", "mobile-app": "mobile-app-kenya", "cybersecurity": "cybersecurity-data-protection",
          "digital-marketing": "digital-marketing-kenya"}

# Feature guides that support each service, linked at the end of every article.
FEATURE_LINKS = {
    "seo": [("ai-lead-generation-kenya-guide", "AI lead generation"),
            ("competitor-monitoring-kenya", "Competitor monitoring"),
            ("business-reports-dashboards-kenya", "Reports and dashboards")],
    "mobile-app": [("mpesa-payments-business-system", "M-Pesa payments"),
                   ("smart-business-alerts-autopilot", "Smart alerts"),
                   ("automated-follow-ups-whatsapp-email", "Automated follow-ups")],
    "cybersecurity": [("staff-attendance-management-kenya", "Staff and access management"),
                      ("smart-business-alerts-autopilot", "Smart alerts"),
                      ("mpesa-payments-business-system", "Verified M-Pesa payments")],
    "digital-marketing": [("lead-pipeline-management-kenya", "Lead pipeline management"),
                          ("unified-inbox-whatsapp-instagram-email", "Unified inbox"),
                          ("ai-lead-generation-kenya-guide", "AI lead generation")],
}


def _how(service, v):
    steps = {
        "seo": [
            ("Audit", f"We check your site's speed, mobile experience, indexing and how you rank today against other {v['bizs']}."),
            ("Research", f"We find the exact phrases {v['people']} type into Google, and how many people search for each."),
            ("Fix", "We repair the technical issues that hold you back: slow pages, broken links, missing titles and structured data."),
            ("Build", f"We create and improve the pages that match those searches: your {v['items']}, locations and guides."),
            ("Local", "We complete and optimise your Google Business Profile and build reviews."),
            ("Measure", "Every month you see rankings, traffic and, most importantly, the enquiries that came from search."),
        ],
        "mobile-app": [
            ("Discover", f"We map what {v['people']} and your {v['team']} need to do, and what they do most often."),
            ("Design", "We design screens you can click through before any code is written."),
            ("Build", "One codebase for Android and iOS, connected to your system, with M-Pesa built in."),
            ("Test", "We test on real phones, including budget Android devices and slow networks."),
            ("Launch", "We publish to Google Play and the App Store and help you get your first users."),
            ("Improve", "Usage analytics show what people use, and we keep improving the app."),
        ],
        "cybersecurity": [
            ("Assess", f"We review your website, email, systems, devices and how your {v['team']} handle data."),
            ("Prioritise", "You get a plain-language report ranking the risks by impact, with clear fixes."),
            ("Harden", "We fix vulnerabilities, set up multi-factor authentication, access controls and encrypted backups."),
            ("Train", "Your staff learn to recognise phishing, fake payment requests and social engineering."),
            ("Comply", "We help with Data Protection Act requirements: policies, consent, records and breach procedures."),
            ("Monitor", "Ongoing monitoring and alerts, so problems are caught early."),
        ],
        "digital-marketing": [
            ("Brand", f"We define how your {v['biz']} looks and sounds, so everything you publish feels consistent."),
            ("Plan", f"A content calendar built around what {v['people']} care about, not random posting."),
            ("Create", "Photos, short videos, graphics and copy produced for each channel."),
            ("Advertise", "Targeted campaigns on Meta, Google, TikTok or LinkedIn, depending on where your customers are."),
            ("Capture", "Every enquiry from every campaign lands in your pipeline, with its source recorded."),
            ("Report", "Monthly reports on cost per lead, conversions and revenue, so the budget goes where it works."),
        ],
    }[service]
    return "<ol>" + "".join(f"<li><strong>{t}</strong>: {d}</li>" for t, d in steps) + "</ol>"


def _why(service, niche, v):
    noun = NICHE_BY_SLUG[niche]["noun"]
    name = ("an " if noun[0] in "aeiou" else "a ") + noun
    return {
        "seo": (f"<p>Paid ads stop the moment you stop paying. SEO keeps working. A page that ranks for a search "
                f"{v['people']} make every day can bring enquiries for years. For {name}, that means a steady flow of "
                f"people who are already looking for what you offer, at a lower cost per lead than advertising.</p>"),
        "mobile-app": (f"<p>An app is worth building when {v['people']} interact with you repeatedly. For {name}, that "
                       f"means less time on the phone for your {v['team']}, faster payments, fewer missed appointments or "
                       f"updates, and a direct channel to {v['people']} without paying for every SMS.</p>"),
        "cybersecurity": (f"<p>Security incidents are rarely sophisticated. Most start with a weak password, an unpatched "
                          f"website or a convincing email. For {name}, one incident can mean lost money, lost data, "
                          f"regulatory trouble and lost trust. Prevention costs a fraction of recovery.</p>"),
        "digital-marketing": (f"<p>Marketing only works when it is consistent and measured. For {name}, that means "
                              f"knowing which posts, ads and campaigns bring {v['people']} who actually buy, and putting "
                              f"your budget there, instead of guessing.</p>"),
    }[service]


HEAD = {"seo": "Ask yourself", "mobile-app": "Would an app help?", "cybersecurity": "Be honest with yourself",
        "digital-marketing": "Ask yourself"}
WHAT = {"seo": "What our SEO work includes", "mobile-app": "What your app can include",
        "cybersecurity": "What we put in place", "digital-marketing": "What we deliver"}
CTA = {
    "seo": ("What if Google sent you new enquiries every week?",
            "We will show you where you rank today, and what it would take to get to page one. Free.",
            "Hi BlackCodeLabs, I want SEO for my {noun}."),
    "mobile-app": ("What if your customers had your business in their pocket?",
                   "Tell us your idea and we will show you what the app would look like.",
                   "Hi BlackCodeLabs, I want a mobile app for my {noun}."),
    "cybersecurity": ("Do you know how exposed your business is?",
                      "Get a free first security check of your website and email.",
                      "Hi BlackCodeLabs, I want a security check for my {noun}."),
    "digital-marketing": ("What if every shilling of marketing could be traced to a lead?",
                          "We will review your brand and channels and show you what we would change.",
                          "Hi BlackCodeLabs, I want digital marketing for my {noun}."),
}
EXCERPT = {
    "seo": "A practical guide to SEO for {aud}: what to fix, what to publish and how to turn Google searches into enquiries.",
    "mobile-app": "What a mobile app can do for {aud}: features, costs, timelines and how it connects to your system.",
    "cybersecurity": "How {aud} can prevent fraud, protect data and comply with the Kenya Data Protection Act, without a big IT team.",
    "digital-marketing": "How {aud} can use branding, social media and ads to bring in leads they can actually measure.",
}


def _results(service, v):
    return {
        "seo": [f"More {v['people']} finding you on Google and Google Maps, without paying per click.",
                "A lower cost per enquiry than paid advertising, improving month after month.",
                "Pages that answer real questions, so visitors arrive already trusting you.",
                "Clear monthly numbers: which searches bring traffic, and which traffic becomes enquiries."],
        "mobile-app": [f"Fewer routine calls to your {v['team']}, because {v['people']} can help themselves.",
                       "Faster payments through M-Pesa built into the app.",
                       f"Push notifications that reach {v['people']} instantly and cost nothing per message.",
                       f"A direct, branded relationship with {v['people']} that keeps them coming back."],
        "cybersecurity": ["Fraudulent payment requests caught before money leaves.",
                          "Only the right people can see sensitive records, and every access is logged.",
                          "Backups that let you recover in hours, not weeks, after an incident.",
                          "Evidence of compliance with the Kenya Data Protection Act, 2019, if you are ever asked."],
        "digital-marketing": [f"A recognisable brand that {v['people']} remember and trust.",
                              "Consistent content without your team scrambling to post.",
                              "Ads targeted to the people most likely to buy, with wasted spend cut.",
                              "A clear cost per lead and per sale, so you know what to scale."],
    }[service]


MISTAKES = {
    "seo": ["Expecting results in a week. SEO compounds over months, so start early.",
            "Targeting only broad terms instead of specific local searches that convert.",
            "Copying the same text across pages, which Google ignores.",
            "Measuring traffic instead of enquiries."],
    "mobile-app": ["Building an app nobody needs often. An app must solve a frequent task.",
                   "Ignoring budget Android phones, which most Kenyan users carry.",
                   "Launching without connecting the app to your real system, so data is duplicated.",
                   "Forgetting to plan how people will find and download it."],
    "cybersecurity": ["Assuming you are too small to be targeted.",
                      "Sharing one password across staff, and never removing former employees.",
                      "Keeping backups on the same machine or network as the original data.",
                      "Treating security as a one-off project instead of a habit."],
    "digital-marketing": ["Posting without a plan or a clear audience.",
                          "Judging campaigns by likes instead of leads and sales.",
                          "Running ads with no follow-up system for the enquiries they produce.",
                          "Inconsistent branding that makes the business look smaller than it is."],
}

TIMELINE = {
    "seo": "Technical fixes and Google Business Profile improvements show results within weeks. New pages usually start "
           "ranking within two to four months, and results keep growing from there. We agree a monthly plan and budget "
           "up front, with no long lock-in.",
    "mobile-app": "A focused first version usually takes eight to twelve weeks, depending on features and integrations. "
                  "You get a fixed quote after the design stage, so there are no surprises, and support after launch.",
    "cybersecurity": "The first assessment takes about a week. Critical fixes follow immediately, and most businesses "
                     "are in a much stronger position within a month. Ongoing monitoring is a simple monthly plan.",
    "digital-marketing": "Brand work takes two to four weeks. Content and campaigns start right after, and you see lead "
                         "numbers from the first month. Ad budgets are agreed with you and paid directly to the platforms.",
}


def _build(niche, service, d):
    v, n = VOCAB[niche], NICHE_BY_SLUG[niche]
    title, sub, wa = CTA[service]
    links = "".join(f'<li><a href="/Blogs/post/{s}/">{t}</a></li>' for s, t in FEATURE_LINKS[service])
    return post(
        niche, service, f"{PREFIX[niche]}-{SUFFIX[service]}", d["title"],
        f"{d['hook'].split('. ')[0]}. " + EXCERPT[service].format(aud=n["audience"]),
        6,
        f"<p>{d['hook']}</p>",
        f"<h2>{HEAD[service]}</h2>", ul(*d["q"]),
        f"<h2>{WHAT[service]}</h2>", ul(*d["b"]),
        "<h2>Why it matters</h2>", _why(service, niche, v),
        cta(title, sub, wa.format(noun=n["noun"])),
        "<h2>What you can expect</h2>", ul(*_results(service, v)),
        "<h2>How we work</h2>", _how(service, v),
        "<h2>Mistakes to avoid</h2>", ul(*MISTAKES[service]),
        "<h2>Timeline and cost</h2>", f"<p>{TIMELINE[service]}</p>",
        "<h2>Works with the rest of your system</h2>",
        f"<p>Nothing we build stands alone. It connects to the AI ERP, lead pipeline and alerts we build for {n['audience']}. "
        f"Read more about the features behind it:</p><ul>{links}</ul>",
        hub(niche, n["name"]),
    )


POSTS = [_build(niche, svc, data[niche])
         for niche in PREFIX
         for svc, data in (("seo", SEO), ("mobile-app", APP), ("cybersecurity", CYBER), ("digital-marketing", MKT))]
