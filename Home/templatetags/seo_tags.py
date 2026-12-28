"""Template filters that keep <title> and <meta description> inside the lengths search engines display."""
import re

from django import template

register = template.Library()


def _clip(text, limit, ellipsis):
    text = re.sub(r"\s+", " ", str(text or "")).strip()
    if len(text) <= limit:
        return text
    cut = text[: limit - (1 if ellipsis else 0)]
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]  # never cut a word in half
    cut = cut.rstrip(" ,;:-–—(&/|")
    return cut + ("…" if ellipsis else "")


@register.filter
def seo_title(value, limit=44):
    """Title text that fits `limit` characters (default leaves room for ' | BlackCodeLabs')."""
    return _clip(value, int(limit), ellipsis=False)


@register.filter
def seo_desc(value, limit=155):
    """Meta description of at most `limit` characters, ending on a whole word."""
    return _clip(value, int(limit), ellipsis=True)


@register.filter
def clip_words(value, limit=90):
    """One-line summary for cards: whole words only."""
    return _clip(value, int(limit), ellipsis=True)
