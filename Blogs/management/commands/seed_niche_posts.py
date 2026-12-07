"""Create (or update) the industry articles shipped in Blogs/content/.

    python manage.py seed_niche_posts             # create missing posts, leave existing ones alone
    python manage.py seed_niche_posts --update    # also refresh text, niche, service and image of existing ones
    python manage.py seed_niche_posts --dry-run

Cover images come from Blogs/content/niche_images/<slug>.jpg.
"""
from datetime import timedelta
from pathlib import Path

from django.contrib.auth import get_user_model
from django.core.files import File
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from Blogs.content import ALL_POSTS, FEATURE_POSTS, GENERAL_POSTS
from Blogs.content.kit import reading_minutes
from Blogs.models import Category, Post

IMAGES = Path(__file__).resolve().parents[2] / "content" / "niche_images"


class Command(BaseCommand):
    help = "Seed the industry (niche) blog posts."

    def add_arguments(self, parser):
        parser.add_argument("--update", action="store_true", help="Refresh existing posts too")
        parser.add_argument("--dry-run", action="store_true")
        parser.add_argument("--author", help="Username to publish as (default: first superuser)")

    def handle(self, *args, **o):
        User = get_user_model()
        author = (User.objects.filter(**{User.USERNAME_FIELD: o["author"]}).first() if o.get("author")
                  else User.objects.filter(is_superuser=True).order_by("pk").first())
        if not author:
            raise CommandError("No author found. Create a superuser or pass --author.")
        now = timezone.now()
        created = updated = skipped = 0
        with transaction.atomic():
            for i, p in enumerate(FEATURE_POSTS + ALL_POSTS + GENERAL_POSTS):
                existing = Post.objects.filter(slug=p["slug"]).first()
                if existing and not o["update"]:
                    skipped += 1
                    continue
                if o["dry_run"]:
                    self.stdout.write(f"{'update' if existing else 'create'}  {p['slug']}")
                    continue
                post = existing or Post(slug=p["slug"], author=author, status="published",
                                        published_at=now - timedelta(hours=i * 7))
                post.title, post.excerpt, post.body = p["title"], p["excerpt"], p["body"]
                post.niche, post.service, post.read_minutes = p["niche"], p["service"], reading_minutes(p["body"])
                post.category = Category.objects.get_or_create(name=p["category"])[0]
                img = IMAGES / f"{p['slug']}.jpg"
                if img.exists() and (not existing or o["update"]):
                    if post.image:
                        post.image.delete(save=False)
                    with img.open("rb") as fh:
                        post.image.save(img.name, File(fh), save=False)
                post.save()
                if existing:
                    updated += 1
                else:
                    created += 1
        self.stdout.write(self.style.SUCCESS(f"Done: {created} created, {updated} updated, {skipped} already there."))
