from django.urls import path
from . import views

urlpatterns = [
    path('post/<int:pk>/comment/add/', views.add_comment, name='add_comment'),
    path('comment/<int:pk>/delete/', views.delete_comment, name='delete_comment'),
    path('post/<int:pk>/comments/', views.all_comments, name='all_comments'),
    path('post/<int:pk>/like/', views.toggle_like, name='toggle_like'),
]