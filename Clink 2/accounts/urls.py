from . import views
from django.urls import path


urlpatterns = [
    path("register/", views.Registration_view, name="Registration_view"),
    path("login/", views.login_view, name="login_view"),
    path("logout/", views.logout_view, name="logout_view"),

    path("profile/", views.my_profile_view, name="my_profile_view"),
    path("profile/edit/", views.Profile_edit, name="Profile_edit"),
    path("profile/<int:pk>/", views.user_profile_view, name="user_profile_view"),
]
