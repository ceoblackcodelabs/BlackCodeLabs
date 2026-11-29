from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.cache import cache
from django.db.models import Q, Count
from django.http import JsonResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, View, TemplateView

import re

from django.utils.html import strip_tags

from Home.niches import NICHE_BY_SLUG, NICHES

_FAQ_START = re.compile(r"<h2>\s*(Questions we get asked|Frequently asked questions)\s*</h2>", re.I)
_FAQ_PAIR = re.compile(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", re.S)


def extract_faq(html):
    """Q&A pairs from a post's FAQ section, for FAQPage structured data (rich results)."""
    m = _FAQ_START.search(html or "")
    if not m:
        return []
    section = re.split(r"<h2", html[m.end():], maxsplit=1)[0]
    pairs = [(strip_tags(q).strip(), strip_tags(a).strip()) for q, a in _FAQ_PAIR.findall(section)]
    return [p for p in pairs if p[0] and p[1]][:10]

from .models import Post, Category, Comment
from .forms import CommentForm, ContactForm

BLOG_CACHE_TTL = 60 * 15  # 15 minutes


def get_cached_categories():
    """Category list with post counts — identical on every list/detail page,
    so we hit the DB once per cache window instead of on every request."""
    categories = cache.get("blog_categories_with_counts")
    if categories is None:
        categories = list(Category.objects.annotate(post_count=Count("posts")))
        cache.set("blog_categories_with_counts", categories, BLOG_CACHE_TTL)
    return categories


class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"
    paginate_by = 9

    def get_queryset(self):
        qs = Post.objects.filter(status="published").select_related("category", "author")
        cat = self.request.GET.get("category")
        q = self.request.GET.get("q")
        if cat and cat != "all":
            qs = qs.filter(category__slug=cat)
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(excerpt__icontains=q) | Q(body__icontains=q))
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        published = Post.objects.filter(status="published")
        ctx["featured"] = published.filter(featured=True).first()
        ctx["active_category"] = self.request.GET.get("category", "all")
        ctx["query"] = self.request.GET.get("q", "")
        ctx["all_categories"] = get_cached_categories()
        ctx["industries"] = NICHES
        stats = cache.get("blog_list_stats")
        if stats is None:
            stats = {
                "total_posts": published.count(),
                "total_authors": published.values("author").distinct().count(),
                "total_categories": Category.objects.count(),
            }
            cache.set("blog_list_stats", stats, BLOG_CACHE_TTL)
        ctx.update(stats)
        return ctx


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"
    context_object_name = "post"

    def get_queryset(self):
        return Post.objects.filter(status="published").select_related("category", "author")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["comment_form"] = CommentForm()
        ctx["comments"] = self.object.comments.filter(parent__isnull=True).select_related("author").prefetch_related("replies__author")
        published = Post.objects.filter(status="published").exclude(pk=self.object.pk)
        niche = NICHE_BY_SLUG.get(self.object.niche)
        if niche:
            # Industry posts only point at the same industry: that's the visitor's world.
            same = list(published.filter(niche=self.object.niche).order_by("-published_at")[:6])
            ctx["niche"] = niche
            ctx["niche_posts"] = same
            ctx["related"] = same[:3]
        else:
            ctx["related"] = published[:3]
        ctx["liked"] = self.request.user.is_authenticated and self.object.likes.filter(pk=self.request.user.pk).exists()
        ctx["author_post_count"] = Post.objects.filter(author=self.object.author, status="published").count()
        ctx["author_comment_count"] = Comment.objects.filter(author=self.object.author).count()
        if not niche:
            ctx["popular_posts"] = published[:5]
        ctx["all_categories"] = get_cached_categories()
        ctx["faq"] = extract_faq(self.object.body)
        return ctx


class CommentCreateView(LoginRequiredMixin, View):
    def post(self, request, slug):
        post = get_object_or_404(Post, slug=slug, status="published")
        form = CommentForm(request.POST)
        parent_id = request.POST.get("parent")
        if form.is_valid():
            c = form.save(commit=False)
            c.post = post
            c.author = request.user
            if parent_id:
                try:
                    c.parent = post.comments.get(pk=parent_id)
                except Comment.DoesNotExist:
                    pass
            c.save()
            messages.success(request, "Your comment was posted.")
        else:
            messages.error(request, "Please write a comment before posting.")
        return redirect(post.get_absolute_url() + "#comments")


class PostLikeView(LoginRequiredMixin, View):
    def post(self, request, slug):
        post = get_object_or_404(Post, slug=slug, status="published")
        if post.likes.filter(pk=request.user.pk).exists():
            post.likes.remove(request.user)
            liked = False
        else:
            post.likes.add(request.user)
            liked = True
        return JsonResponse({"liked": liked, "count": post.likes.count()})


class CommentLikeView(LoginRequiredMixin, View):
    def post(self, request, pk):
        c = get_object_or_404(Comment, pk=pk)
        if c.likes.filter(pk=request.user.pk).exists():
            c.likes.remove(request.user)
            liked = False
        else:
            c.likes.add(request.user)
            liked = True
        return JsonResponse({"liked": liked, "count": c.likes.count()})


class ContactView(CreateView):
    form_class = ContactForm
    template_name = "blog/contact.html"
    success_url = reverse_lazy("blog:contact")

    def form_valid(self, form):
        messages.success(self.request, "Message sent — we'll get back to you soon.")
        return super().form_valid(form)


class AboutView(TemplateView):
    template_name = "blog/about.html"
