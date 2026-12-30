"""SEO / AI-discovery plumbing: robots.txt, llms.txt, IndexNow, www redirect."""
import json
import re
import threading
import urllib.request

from django.conf import settings
from django.http import Http404, HttpResponse, HttpResponsePermanentRedirect
from django.urls import Resolver404, resolve, reverse

AI_BOTS = [
    "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
    "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot", "Applebot-Extended",
    "Bingbot", "Googlebot", "DuckDuckBot", "CCBot", "Amazonbot", "Meta-ExternalAgent",
]
PRIVATE = ["/devAdmin/", "/accounts/", "/auth/", "/api/", "/studio/", "/qr-code/image/"]


def robots_txt(request):
    site_url = settings.SITE_URL
    rules = "\n".join(f"Disallow: {p}" for p in PRIVATE)
    blocks = [f"User-agent: *\nAllow: /\n{rules}"]
    # Named blocks so the intent is explicit: search engines and AI assistants may crawl public pages.
    for bot in AI_BOTS:
        blocks.append(f"User-agent: {bot}\nAllow: /\n{rules}")
    blocks.append(f"Sitemap: {site_url}/sitemap.xml\n# AI summary of this site: {site_url}/llms.txt")
    return HttpResponse("\n\n".join(blocks) + "\n", content_type="text/plain")


def llms_txt(request, full=False):
    """Plain-markdown site summary for AI assistants (llmstxt.org convention)."""
    from Home.models import Solution, SiteSettings, PortfolioProject
    from Home.niches import NICHES
    from Home import home_content as hc
    from Blogs.models import Post
    u = settings.SITE_URL
    site = SiteSettings.load()
    L = [
        "# BlackCodeLabs",
        "",
        "> BlackCodeLabs is a software development company in Nairobi, Kenya. We build custom websites, "
        "web platforms, mobile apps (iOS and Android), APIs, M-Pesa integrations, AI chatbots and business "
        "automation for businesses in Kenya and across Africa. Fixed project pricing in KES. Free consultation.",
        "",
        "## Facts",
        "- Name: BlackCodeLabs (also written BlackCodeLabs Kenya, domain blackcodelab.com)",
        f"- Location: {site.location}. Serves clients across East Africa and internationally.",
        "- Specialities: custom software, M-Pesa payments, WhatsApp and AI automation.",
        "- Pricing starts around KES 45,000 for a business website, KES 150,000 for a custom web platform "
        "or store with M-Pesa, and KES 450,000 for a mobile app with backend. See the pricing page.",
        f"- Projects delivered: {site.projects_delivered}+",
        "",
        "## Contact",
        f"- Email: {site.email}",
        f"- Phone: {site.phone_display}",
        f"- WhatsApp: {site.whatsapp_display} (https://wa.me/{site.whatsapp_digits})",
        f"- Hours ({site.hours_timezone}): Mon-Fri {site.hours_weekdays}; Sat {site.hours_saturday}; Sun {site.hours_sunday}",
        f"- Typical response time: {site.response_time}",
        f"- Contact page: {u}/contact/",
        "",
        "## Key pages",
        f"- [Home]({u}/): overview of services and work",
        f"- [Solutions]({u}/solutions/): everything we build",
        f"- [Pricing]({u}/pricing/): fixed project prices in KES",
        f"- [Portfolio]({u}/portfolio/): client projects",
        f"- [Industries]({u}/industries/): software for specific industries",
        f"- [Blog]({u}/blogs/): guides on software, M-Pesa, SEO and automation in Kenya",
        f"- [Contact]({u}/contact/): free consultation",
        "",
        "## Solutions",
    ]
    for s in Solution.objects.filter(is_active=True):
        L.append(f"- [{s.title}]({u}{reverse('solution_detail', kwargs={'slug': s.slug})}): {s.short_description}")
    L += ["", "## Industries we build for"]
    for n in NICHES:
        L.append(f"- [{n['name']}]({u}{reverse('industry_detail', args=[n['slug']])})")
    L += ["", "## Portfolio"]
    for p in PortfolioProject.objects.filter(is_active=True):
        L.append(f"- [{p.title}]({u}{p.get_absolute_url()}): {p.summary}")
    L += ["", "## Frequently asked questions"]
    for q, a in hc.FAQ:
        L.append(f"- **{q}** {a}")
    sameas = site.same_as
    if sameas:
        L += ["", "## Official profiles"] + [f"- {x}" for x in sameas]
    L += ["", "## Recent articles"]
    posts = Post.objects.filter(status="published").order_by("-published_at")
    for p in posts[: (200 if full else 25)]:
        L.append(f"- [{p.title}]({u}{p.get_absolute_url()}): {p.excerpt}")
    return HttpResponse("\n".join(L) + "\n", content_type="text/plain; charset=utf-8")


def llms_full_txt(request):
    return llms_txt(request, full=True)


def indexnow_key_file(request, key):
    if key != settings.INDEXNOW_KEY:
        raise Http404
    return HttpResponse(key, content_type="text/plain")


def indexnow_submit(urls):
    """Tell Bing/Yandex/etc. about new or changed URLs. Returns the HTTP status or None."""
    urls = [u for u in urls if u]
    if not urls or not settings.INDEXNOW_KEY:
        return None
    host = settings.SITE_DOMAIN
    body = json.dumps({
        "host": host, "key": settings.INDEXNOW_KEY,
        "keyLocation": f"{settings.SITE_URL}/{settings.INDEXNOW_KEY}.txt",
        "urlList": urls[:10000],
    }).encode()
    # Some shared-host IPs get 403 from one endpoint; try the next.
    for endpoint in ("https://api.indexnow.org/indexnow", "https://www.bing.com/indexnow", "https://yandex.com/indexnow"):
        req = urllib.request.Request(endpoint, data=body, headers={
            "Content-Type": "application/json; charset=utf-8", "User-Agent": "BlackCodeLabs-IndexNow/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                return r.status
        except Exception:
            continue
    return None


def indexnow_async(urls):
    if settings.DEBUG or not settings.INDEXNOW_KEY:
        return
    threading.Thread(target=indexnow_submit, args=(urls,), daemon=True).start()


def legacy_blogs_redirect(request, rest=""):
    """/Blogs/... (old mixed-case URLs) -> /blogs/... with a permanent redirect."""
    qs = request.META.get("QUERY_STRING", "")
    return HttpResponsePermanentRedirect(f"/blogs/{rest}" + (f"?{qs}" if qs else ""))


# Old or mistyped URLs that Google still has; each goes to the closest live page.
LEGACY_REDIRECTS = {
    "/index.html": "/",
    "/demo/": "/contact/",
    "/portfolio/verifix/": "/portfolio/verrifix/",
    "/portfolio/marisol/": "/portfolio/marisol-estates/",
    "/portfolio/bcl-production/": "/portfolio/votehub-awards-platform/",
}


class CanonicalPathMiddleware:
    """/Pricing/, /BLOGS/ and //pricing/ -> one 301 to the lowercase single-slash URL (only if that URL exists)."""
    SKIP = ("/static/", "/media/", "/devadmin/", "/accounts/", "/api/", "/studio/", "/qr-code/image")

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path = request.path
        if path.startswith(("/static/", "/media/")):
            return self.get_response(request)
        if path in LEGACY_REDIRECTS:
            return HttpResponsePermanentRedirect(LEGACY_REDIRECTS[path])
        fixed = re.sub(r"/{2,}", "/", path).lower()
        if fixed != path and not fixed.startswith(self.SKIP):
            try:
                resolve(fixed)
            except Resolver404:
                pass
            else:
                qs = request.META.get("QUERY_STRING", "")
                return HttpResponsePermanentRedirect(fixed + (f"?{qs}" if qs else ""))
        return self.get_response(request)


class SecurityHeadersMiddleware:
    """Adds headers Django does not send by default (HSTS is switched on in Cloudflare instead)."""
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        response.headers.setdefault("Permissions-Policy", "camera=(), microphone=(), geolocation=(), payment=(), usb=()")
        return response


class CanonicalHostMiddleware:
    """301 www.blackcodelab.com and the old blackcodelabs.com domain -> blackcodelab.com (one indexed version)."""
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host().split(":")[0].lower()
        if host in (f"www.{settings.SITE_DOMAIN}", "blackcodelabs.com", "www.blackcodelabs.com"):
            return HttpResponsePermanentRedirect(f"{settings.SITE_URL}{request.get_full_path()}")
        return self.get_response(request)
