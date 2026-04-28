from django.urls import path
from .views import IngestDocumentsView

urlpatterns = [
    path('ingest/', IngestDocumentsView.as_view(), name='rag-ingest'),
]
