from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from .ingestor import DocumentIngestor


class IngestDocumentsView(APIView):
    permission_classes = [IsAdminUser]

    def post(self, request):
        documents = request.data.get('documents', [])
        if not documents:
            return Response({'error': 'No documents provided'}, status=400)
        ingestor = DocumentIngestor()
        count = ingestor.ingest(documents)
        return Response({'ingested': count})
