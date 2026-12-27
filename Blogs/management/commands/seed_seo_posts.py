"""Create the three SEO articles in Blogs/content/seo_posts.py (idempotent).

    python manage.py seed_seo_posts [--update]
Cover images: Blogs/content/niche_images/<slug>.jpg. Inline images are static files.
"""
from datetime import timedelta
from pathlib import Path

from django.contrib.auth import get_user_model
from django.core.files import File
from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone

from Blogs.content.kit import reading_minutes
from Blogs.content.seo_posts import POSTS
from Blogs.models import Category, Post

IMAGES = Path(__file__).resolve().parents[2] / "content" / "niche_images"


class Command(BaseCommand):
    help = "Seed the three SEO / AI-search blog posts."

    def add_arguments(self, parser):
        parser.add_argument("--update", action="store_true")

    def handle(self, *a, **o):
        User = get_user_model()
        author = User.objects.filter(is_superuser=True).order_by("pk").first()
        if not author:
            raise CommandError("No superuser to publish as.")
        now, made = timezone.now(), 0
        for i, p in enumerate(POSTS):
            post = Post.objects.filter(slug=p["slug"]).first()
            if post and not o["update"]:
                self.stdout.write(f"skip: {p['slug']}")
                continue
            post = post or Post(slug=p["slug"], author=author, status="published",
                                published_at=now - timedelta(hours=i * 5), featured=(i == 0))
            post.title, post.excerpt, post.body = p["title"], p["excerpt"], p["body"]
            post.read_minutes = reading_minutes(p["body"])
            post.category = Category.objects.get_or_create(name=p["category"])[0]
            img = IMAGES / f"{p['slug']}.jpg"
            if img.exists() and (o["update"] or not post.image):
                if post.image:
                    post.image.delete(save=False)
                with img.open("rb") as fh:
                    post.image.save(f"{p['slug']}-photo.jpg", File(fh), save=False)  # new name busts the CDN cache
            post.save()
            made += 1
            self.stdout.write(self.style.SUCCESS(f"saved: {p['slug']}"))
        self.stdout.write(self.style.SUCCESS(f"Done. {made} saved."))
