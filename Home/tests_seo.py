"""SEO guarantees: redirects, meta lengths, sitemap dates, schema and llms.txt."""
import json
import re

from django.test import TestCase

from Blogs.models import Post
from Home.models import Solution


def ld_types(html):
    out = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        data = json.loads(block)
        for node in data.get("@graph", [data]):
            t = node.get("@type")
            out += t if isinstance(t, list) else [t]
    return out


class SeoTests(TestCase):
    def test_uppercase_and_double_slash_urls_redirect_once(self):
        for bad, good in (("/Pricing/", "/pricing/"), ("//pricing/", "/pricing/"), ("/Blogs/", "/blogs/")):
            r = self.client.get(bad, PATH_INFO=bad)  # PATH_INFO keeps the raw double slash
            self.assertEqual(r.status_code, 301, bad)
            self.assertEqual(r["Location"], good, bad)

    def test_unknown_uppercase_path_is_still_404(self):
        self.assertEqual(self.client.get("/Nope-Not-Here/").status_code, 404)

    def test_titles_and_descriptions_fit_search_results(self):
        for path in ("/", "/contact/", "/solutions/", "/pricing/", "/industries/", "/industries/real-estate/", "/affiliates/"):
            html = self.client.get(path).content.decode()
            title = re.search(r"<title>(.*?)</title>", html, re.S).group(1).strip()
            desc = re.search(r'<meta name="description" content="(.*?)"', html, re.S).group(1)
            self.assertLessEqual(len(title), 60, f"{path}: {title}")
            self.assertLessEqual(len(desc), 155, f"{path}: {len(desc)}")

    def test_blog_post_title_and_description_are_trimmed(self):
        post = Post.objects.filter(status="published").order_by("-published_at").first()
        if post is None:
            self.skipTest("no posts")
        html = self.client.get(post.get_absolute_url()).content.decode()
        title = re.search(r"<title>(.*?)</title>", html, re.S).group(1).strip()
        desc = re.search(r'<meta name="description" content="(.*?)"', html, re.S).group(1)
        self.assertLessEqual(len(title), 60)
        self.assertLessEqual(len(desc), 155)
        self.assertIn("BlogPosting", ld_types(html))

    def test_sitemap_has_lastmod_for_every_url(self):
        xml = self.client.get("/sitemap.xml").content.decode()
        entries = re.findall(r"<url>(.*?)</url>", xml, re.S)
        self.assertTrue(entries)
        self.assertFalse([e for e in entries if "<lastmod>" not in e])
        self.assertNotIn("/Blogs/", xml)

    def test_home_and_contact_schema(self):
        self.assertIn("FAQPage", ld_types(self.client.get("/").content.decode()))
        contact = ld_types(self.client.get("/contact/").content.decode())
        self.assertIn("FAQPage", contact)
        self.assertIn("ContactPage", contact)
        self.assertIn("ProfessionalService", contact)

    def test_email_is_protected_from_cloudflare_rewriting(self):
        html = self.client.get("/contact/").content.decode()
        self.assertIn("<!--email_off-->", html)

    def test_solution_pages_have_unique_copy_and_faq_schema(self):
        sol = Solution.objects.create(slug="security", title="Security Solutions", short_description="Penetration testing and ODPC compliance.",
                                      detailed_description="Detail.", icon_class="fa-shield-alt", features="One\nTwo")
        html = self.client.get(sol.get_absolute_url()).content.decode()
        for needle in ("Who this is for", "How we work", "Common questions", "ODPC"):
            self.assertIn(needle, html)
        self.assertIn("FAQPage", ld_types(html))
        self.assertIn("Service", ld_types(html))

    def test_portfolio_page_has_details_and_a_proper_description(self):
        from Home.models import PortfolioProject
        pr = PortfolioProject.objects.create(title="Topnotch Tints", client_name="Wakaira", category="web", summary="A website for Tint shop",
                                             technologies="Django, PostgreSQL", completed_year=2025)
        html = self.client.get(pr.get_absolute_url()).content.decode()
        self.assertIn("Project details", html)
        self.assertIn("Wakaira", html)
        desc = re.search(r'<meta name="description" content="(.*?)"', html, re.S).group(1)
        self.assertGreater(len(desc), 70)
        self.assertLessEqual(len(desc), 155)

    def test_llms_txt_lists_contact_details_and_portfolio(self):
        txt = self.client.get("/llms.txt").content.decode()
        for needle in ("## Contact", "WhatsApp:", "## Portfolio", "## Frequently asked questions"):
            self.assertIn(needle, txt)

    def test_permissions_policy_header(self):
        self.assertIn("camera=()", self.client.get("/").headers.get("Permissions-Policy", ""))


class GoogleReviewsTests(TestCase):
    def setUp(self):
        from django.core.cache import cache
        cache.clear()
        self.addCleanup(cache.clear)

    def test_home_shows_saved_rating_without_an_api_key(self):
        from Home.models import SiteSettings
        s = SiteSettings.load(); s.google_rating = "4.9"; s.google_review_count = 14; s.save()
        html = self.client.get("/").content.decode()
        self.assertIn("gbadge", html)
        self.assertIn("14 reviews", html)

    def test_live_reviews_replace_saved_numbers(self):
        from unittest import mock
        from django.test import override_settings
        fake = {"rating": 5.0, "userRatingCount": 20, "googleMapsUri": "https://maps.google.com/?cid=1",
                "reviews": [{"rating": 5, "text": {"text": "Delivered on time and the M-Pesa checkout works well."},
                             "authorAttribution": {"displayName": "Test Client", "uri": "https://maps.google.com/u/1"},
                             "relativePublishTimeDescription": "a week ago"}]}
        with override_settings(GOOGLE_PLACES_API_KEY="k", GOOGLE_PLACE_ID="pid"), \
                mock.patch("Home.google_reviews._call", return_value=fake):
            html = self.client.get("/").content.decode()
        self.assertIn("20 reviews", html)
        self.assertIn("Test Client", html)
        self.assertIn("Google review", html)

    def test_api_failure_does_not_break_the_page(self):
        from unittest import mock
        from django.test import override_settings
        with override_settings(GOOGLE_PLACES_API_KEY="k", GOOGLE_PLACE_ID="pid"), \
                mock.patch("Home.google_reviews._call", side_effect=OSError("boom")):
            self.assertEqual(self.client.get("/").status_code, 200)


class PortfolioStackHiddenTests(TestCase):
    def test_tech_stack_not_shown(self):
        from Home.models import PortfolioProject
        p = PortfolioProject.objects.create(title="Secret Stack", summary="A test project summary for the page.",
                                            technologies="Django, PostgreSQL", completed_year=2025)
        html = self.client.get(p.get_absolute_url()).content.decode()
        self.assertNotIn("Built with:", html)
        self.assertNotIn("PostgreSQL", html)


class LegacyRedirectTests(TestCase):
    def test_old_urls_redirect(self):
        for old, new in [("/index.html", "/"), ("/demo/", "/contact/"),
                         ("/portfolio/verifix/", "/portfolio/verrifix/"),
                         ("/portfolio/marisol/", "/portfolio/marisol-estates/"),
                         ("/portfolio/bcl-production/", "/portfolio/votehub-awards-platform/")]:
            r = self.client.get(old)
            self.assertEqual(r.status_code, 301, old)
            self.assertEqual(r["Location"], new)
