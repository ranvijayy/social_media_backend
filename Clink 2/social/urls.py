from django.urls import path 

from . import views

urlpatterns = [
    path("follow/<int:pk>/", views.follow, name="follow"),
    path("unfollow/<int:pk>/",views.Unfollow, name="unfollow"),
    path("follower_list/<int:pk>/",views.followers_list, name="follower_list"),
    path("following_list/<int:pk>/",views.following_list, name="following_list"),
    path("mutual/<int:pk>/",views.mutual, name="mutual"),
    
]