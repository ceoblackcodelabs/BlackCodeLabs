"""Generates the branded cover + inline graphics for the three SEO blog posts.
Run from the repo root:  ../bin/python3 scripts/make_seo_blog_images.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
COVERS = ROOT / "Blogs/content/niche_images"
INLINE = ROOT / "Home/static/assets/images/blog"
LOGO = ROOT / "Home/static/assets/images/logo-mark.png"
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BG, FG, MUTE, LINE, ACC = (10, 10, 10), (245, 245, 245), (160, 160, 155), (48, 48, 48), (192, 57, 43)


def font(p, s):
    return ImageFont.truetype(p, s)


def canvas(w, h):
    im = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(im)
    for x in range(0, w, 60):          # subtle grid
        d.line([(x, 0), (x, h)], fill=(18, 18, 18))
    for y in range(0, h, 60):
        d.line([(0, y), (w, y)], fill=(18, 18, 18))
    return im, d


def wrap(d, text, f, maxw):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            line = t
        else:
            out.append(line)
            line = w
    return out + [line]


def brand(im, d, w, h):
    try:
        lg = Image.open(LOGO).convert("RGBA").resize((54, 54))
        im.paste(lg, (60, h - 110), lg)
    except Exception:
        pass
    d.text((128, h - 100), "BlackCodeLabs", font=font(B, 28), fill=FG)
    d.text((128, h - 66), "blackcodelab.com", font=font(R, 20), fill=MUTE)


def cover(slug, kicker, title):
    w, h = 1200, 630
    im, d = canvas(w, h)
    d.rectangle([60, 70, 70, 190], fill=ACC)
    d.text((92, 70), kicker.upper(), font=font(B, 26), fill=ACC)
    f = font(B, 64)
    y = 130
    for ln in wrap(d, title, f, 1020):
        d.text((92, y), ln, font=f, fill=FG)
        y += 80
    brand(im, d, w, h)
    im.save(COVERS / f"{slug}.jpg", quality=88)


def checklist(name, heading, items):
    w, h = 1200, 150 + len(items) * 78 + 130
    im, d = canvas(w, h)
    d.text((70, 50), heading, font=font(B, 42), fill=FG)
    d.line([(70, 112), (330, 112)], fill=ACC, width=5)
    y = 150
    for i, t in enumerate(items, 1):
        d.rounded_rectangle([70, y, 1130, y + 62], 12, outline=LINE, width=2, fill=(16, 16, 16))
        d.ellipse([86, y + 12, 124, y + 50], fill=ACC)
        d.text((105 - d.textlength(str(i), font=font(B, 22)) / 2, y + 18), str(i), font=font(B, 22), fill=FG)
        d.text((148, y + 17), t, font=font(R, 28), fill=FG)
        y += 78
    brand(im, d, w, h)
    im.save(INLINE / f"{name}.jpg", quality=88)


def flow(name, heading, steps):
    w, h = 1200, 675
    im, d = canvas(w, h)
    d.text((70, 50), heading, font=font(B, 42), fill=FG)
    d.line([(70, 112), (330, 112)], fill=ACC, width=5)
    n = len(steps)
    bw = (w - 140 - (n - 1) * 30) // n
    for i, (t, sub) in enumerate(steps):
        x = 70 + i * (bw + 30)
        d.rounded_rectangle([x, 200, x + bw, 470], 16, outline=LINE, width=2, fill=(16, 16, 16))
        d.ellipse([x + 20, 218, x + 64, 262], fill=ACC)
        d.text((x + 42 - d.textlength(str(i + 1), font=font(B, 24)) / 2, 226), str(i + 1), font=font(B, 24), fill=FG)
        y = 285
        for ln in wrap(d, t, font(B, 26), bw - 40):
            d.text((x + 20, y), ln, font=font(B, 26), fill=FG)
            y += 34
        y += 8
        for ln in wrap(d, sub, font(R, 20), bw - 40):
            d.text((x + 20, y), ln, font=font(R, 20), fill=MUTE)
            y += 27
        if i < n - 1:
            d.polygon([(x + bw + 4, 322), (x + bw + 26, 335), (x + bw + 4, 348)], fill=ACC)
    brand(im, d, w, h)
    im.save(INLINE / f"{name}.jpg", quality=88)


if __name__ == "__main__":
    cover("best-software-development-company-kenya-checklist", "Buyer's guide",
          "How to Choose the Best Software Company in Kenya")
    cover("get-found-by-chatgpt-gemini-perplexity-kenya", "AI search",
          "How to Get Your Kenyan Business Found by ChatGPT and Gemini")
    cover("local-seo-nairobi-google-business-profile-guide", "Local SEO",
          "Local SEO in Nairobi: Google Business Profile, Maps and Reviews")
    checklist("choose-software-company-checklist", "7 checks before you hire", [
        "Live projects you can open and test", "Fixed written quote, in KES",
        "You own the code and the domain", "Real M-Pesa and API experience",
        "Support and maintenance after launch", "Clients you can phone and ask",
        "Clear timeline with milestones"])
    flow("ai-search-visibility-flow", "How AI assistants find a business", [
        ("Crawl", "Search and AI bots read your public pages"),
        ("Understand", "Schema and clear facts say who you are"),
        ("Verify", "Other sites and reviews confirm it"),
        ("Cite", "Assistants name you in answers")])
    flow("local-seo-steps", "Local SEO in four moves", [
        ("Claim", "Google Business Profile, Apple, Bing Places"),
        ("Match", "Same name, address, phone everywhere"),
        ("Earn", "Reviews and local backlinks"),
        ("Publish", "Useful pages for what people search")])
    checklist("local-seo-checklist", "Profile checklist", [
        "Exact business name, no keyword stuffing", "Primary and secondary categories",
        "Services with short descriptions", "Opening hours and service area",
        "Real photos: team, office, work", "Link to your website and booking page",
        "Ask every happy client for a review"])
