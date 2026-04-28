from django.urls import path
from . import views

urlpatterns = [
    path('', views.ChatView.as_view(), name='chat'),
    path('sessions/<uuid:session_id>/history/', views.SessionHistoryView.as_view(), name='session-history'),
    path('sessions/<uuid:session_id>/', views.SessionCloseView.as_view(), name='session-close'),
    path('webhooks/telegram/', views.TelegramWebhookView.as_view(), name='telegram-webhook'),
    path('webhooks/whatsapp/', views.WhatsAppWebhookView.as_view(), name='whatsapp-webhook'),
]
