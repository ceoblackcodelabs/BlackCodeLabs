from django.conf import settings

from .niches import funnel_config

_FUNNEL = funnel_config()  # constant: computed once per process


def _site():
    from django.db import DatabaseError
    from .models import SiteSettings
    try:
        return SiteSettings.load()
    except DatabaseError:  # table not migrated yet
        return None


def site_meta(request):
    """Makes site-wide SEO/identity settings available in every template
    (base templates, error pages, blog, affiliate, etc.) without importing
    settings directly in each view."""
    site = _site()
    return {
        "SITE_URL": settings.SITE_URL,
        "SITE_DOMAIN": settings.SITE_DOMAIN,
        "SITE_NAME": settings.SITE_NAME,
        "GOOGLE_SITE_VERIFICATION": settings.GOOGLE_SITE_VERIFICATION,
        "BING_SITE_VERIFICATION": settings.BING_SITE_VERIFICATION,
        "GA_MEASUREMENT_ID": settings.GA_MEASUREMENT_ID,
        # Editable in admin → Site settings. The old names are kept so existing templates keep working.
        "SITE": site,
        "WHATSAPP_NUMBER": site.whatsapp_digits if site else settings.WHATSAPP_NUMBER,
        "SOCIAL_TWITTER": site.x_twitter if site else settings.SOCIAL_TWITTER,
        "SOCIAL_LINKEDIN": site.linkedin if site else settings.SOCIAL_LINKEDIN,
        "SOCIAL_GITHUB": site.github if site else settings.SOCIAL_GITHUB,
        "SOCIAL_INSTAGRAM": site.instagram if site else settings.SOCIAL_INSTAGRAM,
        "SOCIAL_YOUTUBE": site.youtube if site else settings.SOCIAL_YOUTUBE,
        "SOCIAL_LINKS": [u for _, u in site.socials] if site else [],
        "FUNNEL_CONFIG": _FUNNEL,
    }
