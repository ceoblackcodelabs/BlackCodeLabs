import datetime
from pathlib import Path

from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import Solution, PortfolioProject


def _file_date(*relative):
    """Date a template last changed on disk: an honest 'last modified' for pages with no database record."""
    times = [Path(settings.BASE_DIR, r).stat().st_mtime for r in relative if Path(settings.BASE_DIR, r).exists()]
    return datetime.datetime.fromtimestamp(max(times), tz=datetime.timezone.utc) if times else None


_STATIC_FILES = {
    "home": ("templates/Home/index.html", "Home/home_content.py"),
    "solutions": ("templates/Home/solutions.html",),
    "pricing": ("templates/Home/pricing.html",),
    "portfolio": ("templates/Home/portfolio.html",),
    "affiliate": ("templates/Affiliates/affiliate.html",),
    "contact": ("templates/Home/contact.html",),
    "qr_generator": ("templates/Home/qr_generator.html",),
    "blog:list": ("Blogs/templates/blog/post_list.html",),
    "industries": ("templates/Home/industries.html", "Home/niches.py"),
}


class StaticViewSitemap(Sitemap):
    changefreq = "weekly"

    def items(self):
        return [
            "home", "solutions", "pricing", "portfolio",
            "affiliate", "contact", "qr_generator", "blog:list", "industries",
        ]

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        return 1.0 if item == "home" else 0.7

    def lastmod(self, item):
        return _file_date(*_STATIC_FILES.get(item, ()))


class SolutionSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.6

    def items(self):
        return Solution.objects.filter(is_active=True)

    def location(self, obj):
        return reverse("solution_detail", kwargs={"slug": obj.slug})

    def lastmod(self, obj):
        return getattr(obj, "updated_at", None)


class PortfolioSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.6

    def items(self):
        return PortfolioProject.objects.filter(is_active=True)

    def location(self, obj):
        return obj.get_absolute_url()

    def lastmod(self, obj):
        return obj.updated_at


class BlogSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        try:
            from Blogs.models import Post
            return Post.objects.filter(status="published")
        except Exception:
            return []

    def location(self, obj):
        return reverse("blog:detail", kwargs={"slug": obj.slug})

    def lastmod(self, obj):
        return obj.updated_at or obj.published_at


class IndustrySitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        from .niches import NICHES
        return [n["slug"] for n in NICHES]

    def location(self, item):
        return reverse("industry_detail", args=[item])

    def lastmod(self, item):
        return _file_date("templates/Home/industry_detail.html", "Home/niches.py")


sitemaps = {
    "static": StaticViewSitemap,
    "solutions": SolutionSitemap,
    "portfolio": PortfolioSitemap,
    "blog": BlogSitemap,
    "industries": IndustrySitemap,
}
