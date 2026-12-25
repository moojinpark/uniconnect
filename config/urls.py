from django.contrib import admin
from django.contrib.auth import views as auth
from django.urls import path

from accounts import views
from feed.views import feed

login_view = auth.LoginView.as_view(template_name="accounts/form.html", extra_context={"title": "Log in"})

urlpatterns = [
    path("", views.home, name="home"),
    path("signup/", views.signup, name="signup"),
    path("login/", login_view, name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
    path("review/", views.review_queue, name="review_queue"),
    path("feed/", feed, name="feed"),
    path("admin/", admin.site.urls),
]
