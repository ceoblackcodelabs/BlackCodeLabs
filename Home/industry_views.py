"""Industry (niche) pages and the first-visit pop-up's lead endpoint."""
import json
import re
from urllib.parse import urlparse

from django.core.cache import cache
from django.http import Http404, JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.cache import cache_page
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from .models import FunnelLead, PortfolioProject
from .niches import ERP_FEATURES, NICHE_BY_SLUG, NICHES, SERVICE_BY_SLUG, SERVICES, icon_svg

PAGE_CACHE = 60 * 5
RATE_LIMIT = 6            # pop-up submissions
RATE_WINDOW = 60 * 60     # per IP per hour
MIN_FILL_MS = 1500        # faster than this is a bot
PHONE_RE = re.compile(r"^[+()\d\s-]{7,20}$")


def _features():
    from Blogs.content.features import FEATURES
    return FEATURES


def _posts():
    from Blogs.models import Post
    return Post.objects.filter(status="published").select_related("category")


def destination(niche, service=""):
    """Where the pop-up sends someone: the newest post for that niche + offer, else the industry page."""
    if service in SERVICE_BY_SLUG:
        post = _posts().filter(niche=niche, service=service).order_by("-published_at").first()
        if post:
            return post.get_absolute_url()
        return reverse("industry_detail", args=[niche]) + "#offers"
    return reverse("industry_detail", args=[niche])


@cache_page(PAGE_CACHE)
@require_GET
def industries_index(request):
    from Blogs.models import Post
    posts = list(Post.objects.filter(status="published").exclude(niche="")
                 .only("niche", "image", "image_url", "service", "slug"))
    cards = []
    for n in NICHES:
        mine = [p for p in posts if p.niche == n["slug"]]
        cover = next((p for p in mine if p.service == "ai-erp"), mine[0] if mine else None)
        cards.append({**n, "svg": icon_svg(n["icon"]), "count": len(mine), "cover": cover.cover() if cover else None})
    services = [{**s, "svg": icon_svg(s["icon"])} for s in SERVICES]
    return render(request, "Home/industries.html", {"cards": cards, "services": services})


@cache_page(PAGE_CACHE)
@require_GET
def industry_detail(request, niche):
    n = NICHE_BY_SLUG.get(niche)
    if not n:
        raise Http404("Unknown industry")
    posts = list(_posts().filter(niche=niche).order_by("-published_at"))
    by_service = {}
    for p in posts:
        by_service.setdefault(p.service, p)
    offers = [{**s, "svg": icon_svg(s["icon"]), "post": by_service.get(s["slug"])} for s in SERVICES]
    hero = by_service.get("ai-erp") or (posts[0] if posts else None)
    proof_qs = {p.slug: p for p in PortfolioProject.objects.filter(slug__in=n["proof"], is_active=True)}
    proof = [proof_qs[s] for s in n["proof"] if s in proof_qs]
    others = [{**x, "svg": icon_svg(x["icon"])} for x in NICHES if x["slug"] != niche]
    live = set(_posts().filter(slug__in=[f["slug"] for f in _features()]).values_list("slug", flat=True))
    guides = [{"slug": f["slug"], "name": f["title"].split(":")[0], "outcome": f["outcomes"].get(niche, "")}
              for f in _features() if f["slug"] in live]
    return render(request, "Home/industry_detail.html", {
        "niche": {**n, "svg": icon_svg(n["icon"]), "display": "Any Business" if niche == "other" else n["name"]}, "offers": offers, "posts": posts, "hero": hero, "proof": proof,
        "features": ERP_FEATURES, "others": others, "guides": guides,
    })


@require_GET
def industry_go(request, niche, service):
    """Pop-up 'skip' path and a shareable link: /industries/<niche>/go/<service>/."""
    if niche not in NICHE_BY_SLUG:
        raise Http404("Unknown industry")
    return redirect(destination(niche, service if service in SERVICE_BY_SLUG else ""))


def _client_ip(request):
    fwd = request.META.get("HTTP_X_FORWARDED_FOR", "")
    ip = (fwd.split(",")[0].strip() if fwd else request.META.get("REMOTE_ADDR", "")) or None
    return ip


def _same_origin(request):
    """Reject cross-site posts. Pages are cached, so a CSRF token can't be relied on here."""
    origin = request.headers.get("Origin") or request.headers.get("Referer") or ""
    if not origin:
        return True  # some privacy setups strip both; the other checks still apply
    return urlparse(origin).netloc == request.get_host()


@csrf_exempt
@require_POST
def funnel_lead(request):
    if len(request.body) > 10_000:
        return JsonResponse({"ok": False, "error": "Too large"}, status=413)
    if not _same_origin(request):
        return JsonResponse({"ok": False, "error": "Forbidden"}, status=403)
    try:
        data = json.loads(request.body.decode() or "{}")
        if not isinstance(data, dict):
            raise ValueError
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({"ok": False, "error": "Bad request"}, status=400)

    def s(key, limit):
        v = data.get(key, "")
        return " ".join(str(v).split())[:limit] if isinstance(v, (str, int, float)) else ""

    niche, service = s("niche", 30), s("service", 30)
    if niche not in NICHE_BY_SLUG:
        return JsonResponse({"ok": False, "error": "Pick an industry"}, status=400)
    if service and service not in SERVICE_BY_SLUG:
        service = ""
    go = destination(niche, service)

    name = s("name", 120)
    company, phone, page = s("company", 160), s("phone", 40), s("page", 300)
    goal = str(data.get("goal", ""))[:1500].strip() if isinstance(data.get("goal", ""), str) else ""
    errors = {}
    if len(name) < 2:
        errors["name"] = "Please tell us your name"
    if phone and not PHONE_RE.match(phone):
        errors["phone"] = "Use digits only, e.g. 0712 345 678"
    if errors:
        return JsonResponse({"ok": False, "errors": errors}, status=422)

    # Bots: honeypot filled or form completed impossibly fast. Answer normally, save nothing.
    try:
        elapsed = int(data.get("elapsed", 0))
    except (TypeError, ValueError):
        elapsed = 0
    if s("website", 200) or elapsed < MIN_FILL_MS:
        return JsonResponse({"ok": True, "redirect": go})

    ip = _client_ip(request)
    key = f"funnel-rate:{ip}"
    count = cache.get(key, 0)
    if count >= RATE_LIMIT:
        return JsonResponse({"ok": False, "error": "Too many requests", "redirect": go}, status=429)
    cache.set(key, count + 1, RATE_WINDOW)

    lead = FunnelLead.objects.create(
        niche=niche, service=service, name=name, company=company, goal=goal, phone=phone,
        page=page, referrer=(request.headers.get("Referer") or "")[:300], ip_address=ip,
        user_agent=(request.headers.get("User-Agent") or "")[:300],
    )
    from .telegram_notify import notify_funnel_lead
    notify_funnel_lead(lead)
    return JsonResponse({"ok": True, "redirect": go})
