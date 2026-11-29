
from django.urls import path
from . import views

urlpatterns = [
    path('', views.conversation_list, name='conversation_list'),

    path(
        'start/<int:user_id>/',
        views.start_conversation,
        name='start_conversation'
    ),

    path(
        '<int:conversation_id>/',
        views.chat_detail,
        name='chat_detail'
    ),

    path(
        '<int:conversation_id>/send/',
        views.send_message,
        name='send_message'
    ),
]
