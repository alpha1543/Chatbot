from django.urls import path
from . import views

app_name = 'chat'

urlpatterns = [
    path('', views.chat_home, name='chat_home'),
    path('create/', views.create_conversation, name='create_conversation'),
    path('<int:convo_id>/rename/', views.rename_conversation, name='rename_conversation'),
    path('<int:convo_id>/delete/', views.delete_conversation, name='delete_conversation'),
    path('<int:convo_id>/messages/', views.load_messages, name='load_messages'),
    path('<int:convo_id>/send/', views.send_message, name='send_message'),
]
