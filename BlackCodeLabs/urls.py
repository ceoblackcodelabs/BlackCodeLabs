"""
URL configuration for BlackCodeLabs project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import re_path, include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
import re

from django.contrib import admin
from django.urls import path, re_path, include
from django.conf import settings
from django.views.static import serve as serve_static_file
from django.contrib.sitemaps.views import sitemap

from Home import api as Home_api
from Home import views as Home_views
from Home.sitemaps import sitemaps
from Home import seo as Home_seo

urlpatterns = [
    path('devAdmin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('projects/', include('Pitchs.urls')),
    path("blogs/", include("Blogs.urls")),
    # Old mixed-case URLs keep working: permanent redirect to the lowercase version.
    re_path(r"^Blogs/(?P<rest>.*)$", Home_seo.legacy_blogs_redirect),
    path("affiliate/", include(("Affiliate.urls", "affiliate"), namespace="affiliate")),
    path('studio/', include('Studio.urls')),
    path('api/v1/services/', Home_api.services_collection, name='api_services'),
    path('api/v1/services/<int:pk>/', Home_api.service_item, name='api_service_item'),
    path('api/v1/solutions/', Home_api.solutions_collection, name='api_solutions'),
    path('api/v1/solutions/<slug:slug>/', Home_api.solution_item, name='api_solution_item'),
    path('api/v1/posts/', Home_api.posts_collection, name='api_posts'),
    path('api/v1/posts/<slug:slug>/', Home_api.post_item, name='api_post_item'),
    path('api/v1/portfolio/', Home_api.portfolio_collection, name='api_portfolio'),
    path('api/v1/portfolio/<slug:slug>/', Home_api.portfolio_item, name='api_portfolio_item'),
    path('robots.txt', Home_seo.robots_txt, name='robots_txt'),
    path('llms.txt', Home_seo.llms_txt, name='llms_txt'),
    path('llms-full.txt', Home_seo.llms_full_txt, name='llms_full_txt'),
    path('<str:key>.txt', Home_seo.indexnow_key_file, name='indexnow_key'),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('', include('Home.urls')),
    path('auth/', include('Users.urls')),
]

# Serve MEDIA_ROOT (user uploads: portfolio covers, blog images, client
# pictures, etc.) directly through Django.
#
# NOTE: django.conf.urls.static.static() is deliberately NOT used here.
# It contains a hard-coded check that registers NO url pattern at all
# whenever settings.DEBUG is False — regardless of any condition you wrap
# around the call. That's what was silently 404-ing every /media/ URL in
# production while working fine on localhost (DEBUG=True there).
#
# Wiring django.views.static.serve directly, gated by our own explicit
# flag, avoids that trap and makes the behavior obvious/toggleable.
if settings.SERVE_MEDIA_VIA_DJANGO:
    _media_url_path = settings.MEDIA_URL.lstrip("/")
    urlpatterns += [
        re_path(
            r"^%s(?P<path>.*)$" % re.escape(_media_url_path),
            serve_static_file,
            {"document_root": settings.MEDIA_ROOT},
        ),
    ]

handler400 = 'Home.views.error_400'
handler403 = 'Home.views.error_403'
handler404 = 'Home.views.error_404'
handler500 = 'Home.views.error_500'