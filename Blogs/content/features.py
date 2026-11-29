"""Renders the in-depth platform feature guides (not tied to one industry)."""
from Home.niches import NICHES

from .features_a import FEATURES_A
from .features_b import FEATURES_B
from .kit import cta, ul

CATEGORY = "Platform Features"
FEATURES = FEATURES_A + FEATURES_B
_TITLE = {f["slug"]: f["title"].split(":")[0] for f in FEATURES}


def _render(f):
    t, sub, wa = f["cta"]
    parts = [
        "".join(f"<p>{p}</p>" for p in f["intro"]),
        "<h2>Sound familiar?</h2>", ul(*f["problems"]),
        f"<h2>What is {f['name']}?</h2>", f"<p>{f['what']}</p>",
        "<h2>How it works in our system</h2>",
        "<ol>" + "".join(f"<li><strong>{a}</strong>: {b}</li>" for a, b in f["steps"]) + "</ol>",
        "<h2>What you get</h2>", ul(*f["capabilities"]),
        cta(t, sub, wa),
        "<h2>What it achieves in your industry</h2>",
        "".join(f'<h3><a href="/industries/{n["slug"]}/">{n["name"]}</a></h3><p>{f["outcomes"][n["slug"]]}</p>'
                for n in NICHES if n["slug"] in f["outcomes"]),
        "<h2>The numbers to watch</h2>", ul(*f["metrics"]),
        "<h2>Mistakes to avoid</h2>", ul(*f["mistakes"]),
        "<h2>How to get started</h2>",
        "<p>Book a free 20-minute demo. We look at how you work today, show you the feature with your own examples, "
        "and give you a clear plan and price. Most businesses are live within a few weeks, with their existing data "
        "imported and their team trained.</p>",
        "<h2>Related features</h2>",
        ul(*(f'<a href="/Blogs/post/{s}/">{_TITLE[s]}</a>' for s in f["related"] if s in _TITLE)),
        "<h2>Frequently asked questions</h2>",
        "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in f["faq"]),
        cta(t, sub, wa),
    ]
    return {"niche": "", "service": "", "slug": f["slug"], "title": f["title"], "excerpt": f["excerpt"],
            "category": CATEGORY, "read_minutes": 8, "body": "".join(parts)}


FEATURE_POSTS = [_render(f) for f in FEATURES]
