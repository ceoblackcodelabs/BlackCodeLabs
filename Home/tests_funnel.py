import json
import shutil
import tempfile
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils.html import escape

from Blogs.content import ALL_POSTS, FEATURE_POSTS
from Blogs.models import Post
from .models import FunnelLead
from .niches import NICHES, SERVICES

STATIC_PLAIN = {"default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
                "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"}}


@override_settings(STORAGES=STATIC_PLAIN, ALLOWED_HOSTS=["*"], API_TOKEN="t0ken")
class FunnelTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.boss = get_user_model().objects.create_superuser("boss", "b@x.co", "pw")

    def setUp(self):
        cache.clear()
        self.media = tempfile.mkdtemp()
        ov = override_settings(MEDIA_ROOT=self.media)
        ov.enable()
        self.addCleanup(ov.disable)
        self.addCleanup(shutil.rmtree, self.media, True)
        self.notify = mock.patch("Home.telegram_notify.notify_funnel_lead").start()
        self.addCleanup(mock.patch.stopall)

    def lead(self, headers=None, **kw):
        data = {"niche": "tourism", "service": "ai-erp", "name": "Jane Wanjiku", "company": "Savanna Trails",
                "goal": "Follow up every enquiry", "phone": "0712 345 678", "website": "", "elapsed": 9000, "page": "/"}
        data.update(kw)
        return self.client.post(reverse("funnel_lead"), json.dumps(data), content_type="application/json", **(headers or {}))

    def seed(self):
        call_command("seed_niche_posts", verbosity=0)

    # ---- the endpoint
    def test_saves_lead_notifies_and_redirects_to_matching_article(self):
        self.seed()
        r = self.lead()
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(r.json()["redirect"], reverse("blog:detail", args=["tourism-ai-erp-tour-operators"]))
        lead = FunnelLead.objects.get()
        self.assertEqual((lead.name, lead.company, lead.niche, lead.service, lead.phone),
                         ("Jane Wanjiku", "Savanna Trails", "tourism", "ai-erp", "0712 345 678"))
        self.notify.assert_called_once()

    def test_without_an_article_it_falls_back_to_the_industry_page(self):
        r = self.lead(service="")
        self.assertEqual(r.json()["redirect"], reverse("industry_detail", args=["tourism"]))
        r = self.lead(service="website-revamp")  # no posts seeded in this test
        self.assertEqual(r.json()["redirect"], reverse("industry_detail", args=["tourism"]) + "#offers")

    def test_validation(self):
        self.assertEqual(self.lead(niche="fishing").status_code, 400)
        r = self.lead(name="J")
        self.assertEqual(r.status_code, 422)
        self.assertIn("name", r.json()["errors"])
        r = self.lead(phone="call me maybe")
        self.assertIn("phone", r.json()["errors"])
        self.assertEqual(self.lead(service="hacking").json()["redirect"], reverse("industry_detail", args=["tourism"]))
        self.assertEqual(self.client.post(reverse("funnel_lead"), "nope", content_type="application/json").status_code, 400)
        self.assertEqual(self.client.get(reverse("funnel_lead")).status_code, 405)

    def test_bots_are_answered_but_not_saved(self):
        self.assertEqual(self.lead(website="http://spam.example").status_code, 200)
        self.assertEqual(self.lead(elapsed=300).status_code, 200)
        self.assertEqual(FunnelLead.objects.count(), 0)
        self.notify.assert_not_called()

    def test_cross_site_posts_are_refused(self):
        r = self.lead(headers={"HTTP_ORIGIN": "https://evil.example"})
        self.assertEqual(r.status_code, 403)
        self.assertEqual(self.lead(headers={"HTTP_ORIGIN": "http://testserver"}).status_code, 200)

    def test_rate_limit(self):
        codes = [self.lead().status_code for _ in range(8)]
        self.assertEqual(codes[:6], [200] * 6)
        self.assertEqual(codes[6:], [429, 429])
        self.assertEqual(FunnelLead.objects.count(), 6)

    def test_long_input_is_trimmed_not_crashing(self):
        r = self.lead(name="A" * 500, company="B" * 500, goal="C" * 5000)
        self.assertEqual(r.status_code, 200)
        lead = FunnelLead.objects.get()
        self.assertEqual((len(lead.name), len(lead.company), len(lead.goal)), (120, 160, 1500))

    # ---- pages
    def test_industry_pages(self):
        self.seed()
        self.assertEqual(self.client.get(reverse("industries")).status_code, 200)
        for n in NICHES:
            r = self.client.get(reverse("industry_detail", args=[n["slug"]]))
            self.assertContains(r, n["headline"])
            self.assertContains(r, f'data-niche="{n["slug"]}"')  # pop-up skips step 1 here
            for s in SERVICES:
                self.assertContains(r, escape(s["name"]))
        self.assertEqual(self.client.get("/industries/fishing/").status_code, 404)
        r = self.client.get(reverse("industry_go", args=["car-dealers", "website-revamp"]))
        self.assertRedirects(r, reverse("blog:detail", args=["car-dealer-website-revamp"]), fetch_redirect_response=False)

    def test_niche_post_only_shows_its_own_industry(self):
        self.seed()
        r = self.client.get(reverse("blog:detail", args=["insurance-ai-lead-follow-up"]))
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.context["niche"]["slug"], "insurance")
        sidebar = r.context["niche_posts"]
        self.assertTrue(sidebar)
        self.assertTrue(all(p.niche == "insurance" for p in sidebar))
        self.assertTrue(all(p.niche == "insurance" for p in r.context["related"]))
        self.assertNotIn("popular_posts", r.context)
        self.assertContains(r, reverse("industry_detail", args=["insurance"]))

    def test_popup_script_is_on_public_pages_and_off_where_it_should_be(self):
        home = self.client.get(reverse("home"))
        self.assertContains(home, 'id="bcl-funnel-data"')
        self.assertContains(home, "funnel.js")
        self.assertContains(self.client.get(reverse("contact")), 'data-funnel="off"')

    # ---- content, API, sitemap
    def test_seed_is_complete_and_idempotent(self):
        self.seed()
        self.seed()
        self.assertEqual(Post.objects.exclude(niche="").count(), len(ALL_POSTS))
        pairs = set(Post.objects.exclude(niche="").values_list("niche", "service"))
        self.assertEqual(len(pairs), len(NICHES) * len(SERVICES))
        self.assertFalse(Post.objects.filter(niche__isnull=False).exclude(niche="").filter(image="").exists())
        features = Post.objects.filter(slug__in=[p["slug"] for p in FEATURE_POSTS])
        self.assertEqual(features.count(), len(FEATURE_POSTS))
        self.assertFalse(features.filter(image="").exists())

    def test_feature_guide_renders_with_faq_and_industry_links(self):
        self.seed()
        slug = FEATURE_POSTS[0]["slug"]
        r = self.client.get(f"/Blogs/post/{slug}/")
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, '"FAQPage"')
        for n in NICHES:
            self.assertContains(r, f'href="/industries/{n["slug"]}/"')

    def test_internal_links_in_seeded_content_resolve(self):
        import re
        self.seed()
        slugs = set(Post.objects.values_list("slug", flat=True))
        for p in ALL_POSTS + FEATURE_POSTS:
            for target in re.findall(r'href="/Blogs/post/([^/"]+)/"', p["body"]):
                self.assertIn(target, slugs, f"{p['slug']} links to missing post {target}")

    def test_nav_has_quote_button_and_no_registration(self):
        r = self.client.get("/industries/")
        self.assertContains(r, "data-bcl-quote", count=2)  # desktop nav + mobile drawer
        self.assertNotContains(r, "Get Started")
        self.assertNotContains(r, "/auth/register/")
        self.assertContains(r, 'href="/auth/login/"')  # footer only
        r = self.client.get("/auth/register/")
        self.assertEqual(r.status_code, 301)
        self.assertEqual(r["Location"], "/auth/login/")
        r = self.client.get("/accounts/signup/")
        self.assertNotContains(r, 'name="password1"', status_code=200)  # allauth shows "sign up closed"

    def test_site_settings_drive_contacts_socials_and_post_buttons(self):
        from .models import SiteSettings
        self.seed()
        site = SiteSettings.load()
        site.phone, site.whatsapp, site.email = "+254700111222", "254733444555", "hello@example.com"
        site.instagram, site.youtube = "https://instagram.com/bcl-test", ""
        site.save()  # clears the cache
        r = self.client.get("/contact/")
        self.assertContains(r, 'href="tel:+254700111222"')
        self.assertContains(r, "+254 700 111 222")
        self.assertContains(r, "hello@example.com")
        self.assertContains(r, "https://instagram.com/bcl-test")
        self.assertNotContains(r, "on YouTube")  # empty profile is hidden
        r = self.client.get(f"/Blogs/post/{ALL_POSTS[0]['slug']}/")
        self.assertContains(r, "https://wa.me/254733444555?text=")
        self.assertContains(r, 'href="tel:+254700111222"')
        self.assertNotContains(r, "[[")
        self.assertEqual(SiteSettings.objects.count(), 1)
        SiteSettings().save()  # a second save still updates the single record
        self.assertEqual(SiteSettings.objects.count(), 1)

    def test_api_accepts_niche_and_service(self):
        h = {"HTTP_AUTHORIZATION": "Bearer t0ken"}
        body = {"title": "Insurer guide", "excerpt": "x", "body": "<p>y</p>", "niche": "insurance", "service": "ai-erp"}
        r = self.client.post(reverse("api_posts"), json.dumps(body), content_type="application/json", **h)
        self.assertEqual(r.status_code, 201, r.content)
        self.assertEqual((r.json()["niche"], r.json()["service"]), ("insurance", "ai-erp"))
        body.update(slug="bad", niche="fishing")
        self.assertEqual(self.client.post(reverse("api_posts"), json.dumps(body), content_type="application/json", **h).status_code, 422)

    def test_sitemap_lists_industries(self):
        r = self.client.get("/sitemap.xml")
        for n in NICHES:
            self.assertContains(r, f"/industries/{n['slug']}/")
