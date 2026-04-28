from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.db.models import Count, Avg
from .models import ConversationLog
from gateway.models import Session


class AnalyticsSummaryView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        total_sessions = Session.objects.count()
        total_logs = ConversationLog.objects.count()
        escalations = ConversationLog.objects.filter(escalated=True).count()
        avg_latency = ConversationLog.objects.aggregate(avg=Avg('latency_ms'))['avg']
        intent_counts = (
            ConversationLog.objects
            .values('intent')
            .annotate(count=Count('id'))
            .order_by('-count')[:10]
        )
        return Response({
            'total_sessions': total_sessions,
            'total_messages': total_logs,
            'escalations': escalations,
            'avg_latency_ms': round(avg_latency or 0),
            'top_intents': list(intent_counts),
        })
