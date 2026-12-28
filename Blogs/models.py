from django.conf import settings
from django.db import models
from django.templatetags.static import static
from django.urls import reverse
from django.utils.text import slugify
from django.utils import timezone

from Home.niches import NICHE_CHOICES, SERVICE_CHOICES
from utils.upload_validators import validate_image_10mb


class Category(models.Model):
    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(max_length=70, unique=True, blank=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Post(models.Model):
    STATUS_CHOICES = [("draft", "Draft"), ("published", "Published")]
    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name="posts")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posts")
    excerpt = models.CharField(max_length=320, help_text="Short summary shown on cards")
    body = models.TextField(help_text="Full post content (HTML allowed)")
    image = models.ImageField(upload_to="posts/", blank=True, null=True, validators=[validate_image_10mb])
    image_url = models.URLField(blank=True, help_text="Optional fallback image URL")
    featured = models.BooleanField(default=False)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="published")
    read_minutes = models.PositiveSmallIntegerField(default=4)
    published_at = models.DateTimeField(default=timezone.now)
    # Industry targeting (see Home/niches.py). Blank = a general post.
    niche = models.CharField(max_length=30, blank=True, default="", db_index=True, choices=NICHE_CHOICES,
                             help_text="Industry this post is written for. Industry posts only show each other in the sidebar.")
    service = models.CharField(max_length=30, blank=True, default="", choices=SERVICE_CHOICES,
                               help_text="Which of our offers the post is about (used by the pop-up redirect).")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, editable=False)
    likes = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="liked_posts", blank=True)

    class Meta:
        ordering = ["-published_at"]
        indexes = [
            models.Index(fields=['status', '-published_at']),
            models.Index(fields=['status', 'featured']),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)[:200] or "post"
            slug, i = base, 2
            while Post.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{i}"
                i += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("blog:detail", kwargs={"slug": self.slug})

    def cover(self):
        if self.image:
            return self.image.url
        return self.image_url or static("assets/images/og-image.jpg")  # self-hosted: the old Unsplash fallback URL now 404s

    def __str__(self):
        return self.title


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="comments")
    parent = models.ForeignKey("self", on_delete=models.CASCADE, null=True, blank=True, related_name="replies")
    body = models.TextField(max_length=2000)
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="liked_comments", blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.author} on {self.post}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180)
    message = models.TextField(max_length=4000)
    created_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.subject} ({self.name})"
