from django.urls import path
from django.views.generic import RedirectView
from . import views

app_name = "accounts"

urlpatterns = [
    path("login/", views.SVLoginView.as_view(), name="login"),
    path("logout/", views.SVLogoutView.as_view(), name="logout"),
    # Self sign-up is closed: client accounts are created by staff. Old links go to the sign-in page.
    path("register/", RedirectView.as_view(pattern_name="accounts:login", permanent=True)),
]
