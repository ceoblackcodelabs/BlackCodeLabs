"""Google reviews for the website.

Pulls the rating, review count and latest reviews from the Google Places API (New) and caches them, so the
home page always shows what is on the Google Business Profile. It stays switched off until two settings exist:

    GOOGLE_PLACES_API_KEY   an API key with "Places API (New)" enabled (needs a Google Cloud billing account)
    GOOGLE_PLACE_ID         optional; looked up automatically from the business name if left empty

Without a key the site falls back to the rating and review count typed into admin > Site settings.
"""
import json
import logging
import urllib.request

from django.conf import settings
from django.core.cache import cache

log = logging.getLogger(__name__)

API = "https://places.googleapis.com/v1"
CACHE_KEY = "google_reviews_v1"
PLACE_KEY = "google_place_id_v1"
OK_TTL = 6 * 3600       # refresh a few times a day
FAIL_TTL = 30 * 60      # back off for half an hour after an error


def _call(url, key, mask, body=None):
    req = urllib.request.Request(
        url, data=json.dumps(body).encode() if body is not None else None,
        headers={"X-Goog-Api-Key": key, "X-Goog-FieldMask": mask, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=4) as r:
        return json.loads(r.read().decode())


def _place_id(key):
    if settings.GOOGLE_PLACE_ID:
        return settings.GOOGLE_PLACE_ID
    pid = cache.get(PLACE_KEY)
    if pid:
        return pid
    data = _call(f"{API}/places:searchText", key, "places.id,places.displayName",
                 {"textQuery": "BlackCodeLabs software company Kenya"})
    for p in data.get("places", []):
        if "blackcodelabs" in (p.get("displayName", {}).get("text", "").lower().replace(" ", "")):
            cache.set(PLACE_KEY, p["id"], 30 * 24 * 3600)
            return p["id"]
    return None


def fetch_google_reviews():
    """Return {'rating', 'count', 'maps_url', 'reviews': [...]} or None. Never raises."""
    key = settings.GOOGLE_PLACES_API_KEY
    if not key:
        return None
    cached = cache.get(CACHE_KEY)
    if cached is not None:
        return cached or None
    try:
        pid = _place_id(key)
        if not pid:
            raise ValueError("place not found")
        d = _call(f"{API}/places/{pid}", key, "rating,userRatingCount,reviews,googleMapsUri")
        out = {
            "rating": d.get("rating"),
            "count": d.get("userRatingCount"),
            "maps_url": d.get("googleMapsUri", ""),
            "reviews": [{
                "author": (r.get("authorAttribution") or {}).get("displayName", "Google user"),
                "author_url": (r.get("authorAttribution") or {}).get("uri", ""),
                "rating": r.get("rating", 5),
                "text": ((r.get("text") or r.get("originalText") or {}).get("text", "")).strip(),
                "when": r.get("relativePublishTimeDescription", ""),
            } for r in d.get("reviews", []) if (r.get("rating") or 0) >= 4],
        }
        out["reviews"] = [r for r in out["reviews"] if r["text"]]
        cache.set(CACHE_KEY, out, OK_TTL)
        return out
    except Exception as exc:  # network, quota, bad key: keep the site working
        log.warning("Google reviews fetch failed: %s", exc)
        cache.set(CACHE_KEY, {}, FAIL_TTL)
        return None


def google_context(site):
    """What the templates need: live data if available, otherwise the numbers saved in Site settings."""
    live = fetch_google_reviews()
    rating = (live or {}).get("rating") or (float(site.google_rating) if site.google_rating else None)
    count = (live or {}).get("count") or site.google_review_count
    if not rating or not count:
        return None
    return {
        "rating": f"{float(rating):.1f}",
        "count": count,
        "url": (live or {}).get("maps_url") or site.map_url or site.google_reviews,
        "write_url": site.google_reviews,
        "reviews": (live or {}).get("reviews", []),
        "live": bool(live),
    }
