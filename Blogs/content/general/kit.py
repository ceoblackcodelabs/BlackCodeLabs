"""Helpers for the general (non-industry) articles: Cloud, Data, DevOps, Developer Life, Emerging Tech,
Startup Engineering and UI/UX."""
from ..kit import cta


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(*items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def table(head, *rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


def faq(*pairs):
    return "<h2>Frequently asked questions</h2>" + "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in pairs)


CTAS = {
    "Cloud Computing": ("Planning a move to the cloud, or a smaller cloud bill?",
                        "We design, migrate and run cloud setups for Kenyan businesses. Tell us what you run today.",
                        "Hi BlackCodeLabs, I'd like help with our cloud setup."),
    "Data & Analytics": ("Want numbers you can actually decide with?",
                         "We build dashboards, data pipelines and reports on top of the systems you already use.",
                         "Hi BlackCodeLabs, I'd like help with data and dashboards."),
    "DevOps & Infrastructure": ("Tired of risky deployments and surprise downtime?",
                                "We set up CI/CD, monitoring and infrastructure that lets your team ship calmly.",
                                "Hi BlackCodeLabs, I'd like help with DevOps and infrastructure."),
    "Developer Life": ("Building something and need senior engineers on it?",
                       "Talk to us about a project, a code review or extra hands for your team.",
                       "Hi BlackCodeLabs, I'd like to talk about a software project."),
    "Emerging Tech": ("Wondering whether a new technology fits your business?",
                      "We will tell you honestly what is worth building now, and build it with you.",
                      "Hi BlackCodeLabs, I'd like advice on a new technology for my business."),
    "Startup Engineering": ("Building a startup and need it built right, and fast?",
                            "We help founders go from idea to a product customers pay for.",
                            "Hi BlackCodeLabs, I'm building a startup and need an engineering partner."),
    "UI/UX Design": ("Want a product people enjoy using?",
                     "We design and build interfaces that are clear, fast and convert.",
                     "Hi BlackCodeLabs, I'd like help with UI/UX design."),
}


def gpost(category, slug, title, excerpt, *parts, faqs=()):
    """A general article: body parts, a CTA in the middle, FAQ, and a closing CTA."""
    t, sub, wa = CTAS[category]
    parts = list(parts)
    mid = max(2, len(parts) // 2)
    body = "".join(parts[:mid]) + cta(t, sub, wa) + "".join(parts[mid:])
    if faqs:
        body += faq(*faqs)
    body += cta(t, sub, wa)
    return {"niche": "", "service": "", "slug": slug, "title": title, "excerpt": excerpt,
            "category": category, "read_minutes": 6, "body": body}
