import json
from channels.generic.websocket import AsyncWebsocketConsumer
from orchestrator.services import ChatService
from gateway.models import Session


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.session_id = self.scope['url_route']['kwargs'].get('session_id')
        await self.accept()

    async def disconnect(self, close_code):
        pass

    async def receive(self, text_data):
        from asgiref.sync import sync_to_async
        data = json.loads(text_data)
        message = data.get('message', '')

        session = await sync_to_async(self._get_session)()
        service = ChatService()
        result = await sync_to_async(service.process)(session=session, message=message)

        await self.send(text_data=json.dumps({
            'reply': result['reply'],
            'intent': result['intent'],
        }))

    def _get_session(self):
        if self.session_id:
            try:
                return Session.objects.get(id=self.session_id, is_active=True)
            except Session.DoesNotExist:
                pass
        return Session.objects.create(platform='web')
