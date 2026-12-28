"""
Cache invalidation for Home app.

The views cache marketing content (tech services, counters, reviews, pricing
plans, portfolio featured list) for CONTENT_CACHE_TTL. Without this, an admin
edit wouldn't show up on the live site until the cache entry expired. These
signals clear the relevant cache key the moment the underlying data changes,
so editors see updates immediately while everyone else still benefits from
the cache between edits.
"""
from django.core.cache import cache
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

from .models import (
    TechServices, DataCounter, ClientReview,
    PricingPlan, PricingFeature, PricingFAQ,
    PortfolioProject,
)


def _clear(*keys):
    for key in keys:
        cache.delete(key)


@receiver([post_save, post_delete], sender=TechServices)
@receiver([post_save, post_delete], sender=DataCounter)
@receiver([post_save, post_delete], sender=ClientReview)
def clear_home_cache(sender, **kwargs):
    _clear("home_page_context")


@receiver([post_save, post_delete], sender=PricingPlan)
@receiver([post_save, post_delete], sender=PricingFeature)
@receiver([post_save, post_delete], sender=PricingFAQ)
def clear_pricing_cache(sender, **kwargs):
    _clear("pricing_page_context")


@receiver([post_save, post_delete], sender=PortfolioProject)
def clear_portfolio_cache(sender, **kwargs):
    _clear("portfolio_featured_projects")


# ---- IndexNow: tell Bing and AI search the moment public content changes -------------------------------------
from django.conf import settings as _settings  # noqa: E402

from .models import Solution, SiteSettings  # noqa: E402
from .seo import indexnow_async  # noqa: E402


@receiver(post_save, sender=PortfolioProject)
@receiver(post_save, sender=Solution)
def ping_indexnow_content(sender, instance, **kwargs):
    if getattr(instance, "is_active", True):
        indexnow_async([f"{_settings.SITE_URL}{instance.get_absolute_url()}"])


@receiver(post_save, sender=SiteSettings)
def ping_indexnow_site(sender, instance, **kwargs):
    indexnow_async([f"{_settings.SITE_URL}/", f"{_settings.SITE_URL}/contact/"])
