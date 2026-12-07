"""Industry (niche) articles and feature guides shipped with the code. Loaded by `manage.py seed_niche_posts`."""
from . import autopilot, car_dealers, extra, healthcare, insurance, law_firms, logistics, other, real_estate, retail, schools, tourism
from .features import FEATURE_POSTS
from .general import GENERAL_POSTS

ALL_POSTS = (real_estate.POSTS + tourism.POSTS + car_dealers.POSTS + insurance.POSTS + schools.POSTS
             + logistics.POSTS + healthcare.POSTS + retail.POSTS + law_firms.POSTS + other.POSTS + extra.POSTS + autopilot.POSTS)
