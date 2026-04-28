import time
import logging
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import status
from drf_spectacular.utils import extend_schema

from .serializers import ChatRequestSerializer, ChatResponseSerializer, SessionSerializer
from .models import Session
from .throttling import ChatAnonThrottle, ChatUserThrottle
from orchestrator.services import ChatService

logger = logging.getLogger('chatbot')


class ChatView(APIView):
    permission_classes = [AllowAny]
    throttle_classes = [ChatAnonThrottle]

    @extend_schema(request=ChatRequestSerializer, responses=ChatResponseSerializer)
    def post(self, request):
        serializer = ChatRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        data = serializer.validated_data
        start = time.time()

        session = self._get_or_create_session(data)

        try:
            service = ChatService()
            result = service.process(
                session=session,
                message=data['message'],
            )
        except Exception as e:
            logger.error(f'ChatService error: {e}', exc_info=True)
            return Response(
                {'error': 'Something went wrong. Please try again.'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        result['session_id'] = str(session.id)
        result['latency_ms'] = int((time.time() - start) * 1000)

        return Response(result, status=status.HTTP_200_OK)

    def _get_or_create_session(self, data):
        session_id = data.get('session_id')
        if session_id:
            try:
                return Session.objects.get(id=session_id, is_active=True)
            except Session.DoesNotExist:
                pass
        return Session.objects.create(
            platform=data['platform'],
            external_user_id=data.get('user_id', 'anonymous'),
        )


class SessionHistoryView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, session_id):
        try:
            session = Session.objects.get(id=session_id)
        except Session.DoesNotExist:
            return Response({'error': 'Session not found'}, status=status.HTTP_404_NOT_FOUND)

        from orchestrator.models import Message
        messages = Message.objects.filter(session=session).order_by('created_at')
        data = [
            {
                'role': m.role,
                'content': m.content,
                'intent': m.intent,
                'created_at': m.created_at.isoformat(),
            }
            for m in messages
        ]
        return Response({'session_id': str(session_id), 'messages': data})


class SessionCloseView(APIView):
    permission_classes = [AllowAny]

    def delete(self, request, session_id):
        try:
            session = Session.objects.get(id=session_id)
            session.is_active = False
            session.save()
            return Response({'status': 'closed'})
        except Session.DoesNotExist:
            return Response({'error': 'Session not found'}, status=status.HTTP_404_NOT_FOUND)


class TelegramWebhookView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        from .adapters import TelegramAdapter
        adapter = TelegramAdapter()
        normalized = adapter.normalize(request.data)
        if not normalized:
            return Response({'ok': True})

        session = Session.objects.get_or_create(
            external_user_id=str(normalized['user_id']),
            platform='telegram',
            defaults={'is_active': True}
        )[0]

        service = ChatService()
        result = service.process(session=session, message=normalized['message'])
        adapter.send_reply(normalized['chat_id'], result['reply'])
        return Response({'ok': True})


class WhatsAppWebhookView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        from .adapters import WhatsAppAdapter
        adapter = WhatsAppAdapter()
        normalized = adapter.normalize(request.data)
        if not normalized:
            return Response({'status': 'ok'})

        session = Session.objects.get_or_create(
            external_user_id=normalized['from'],
            platform='whatsapp',
            defaults={'is_active': True}
        )[0]

        service = ChatService()
        result = service.process(session=session, message=normalized['message'])
        adapter.send_reply(normalized['from'], result['reply'])
        return Response({'status': 'ok'})
