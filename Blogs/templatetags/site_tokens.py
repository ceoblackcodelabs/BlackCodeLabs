"""Fill [[WA]], [[WA_DISPLAY]], [[TEL]], [[TEL_DISPLAY]] and [[EMAIL]] in post bodies from admin → Site settings,
so changing a number in the admin updates every article's buttons."""
from django import template
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter
def site_tokens(html, site):
    if not html or "[[" not in html or not site:
        return html
    for token, value in (("[[WA]]", site.whatsapp_digits), ("[[WA_DISPLAY]]", site.whatsapp_display),
                         ("[[TEL]]", site.phone_tel), ("[[TEL_DISPLAY]]", site.phone_display),
                         ("[[EMAIL]]", site.email)):
        html = html.replace(token, value)
    return mark_safe(html)
