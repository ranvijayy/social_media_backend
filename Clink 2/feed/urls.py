
from django.urls import path
from . import views

urlpatterns = [
    path('', views.feed_view, name='feed'),
    path('public/', views.get_public_posts, name='public_feed'),
    path('following/', views.following_feed, name='following_feed'),
]