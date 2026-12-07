"""General articles (not tied to an industry): 20 each for Cloud, Data, DevOps, Developer Life, Emerging Tech,
Startup Engineering and UI/UX. Loaded by `manage.py seed_niche_posts`."""
from . import cloud, data, devlife, devops, emerging, startup, uiux

GENERAL_POSTS = (cloud.POSTS + data.POSTS + devops.POSTS + devlife.POSTS + emerging.POSTS + startup.POSTS
                 + uiux.POSTS)
