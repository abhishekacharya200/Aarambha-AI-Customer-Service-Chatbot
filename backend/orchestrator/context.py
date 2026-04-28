import json
import logging
from django.core.cache import cache
from django.conf import settings

logger = logging.getLogger('chatbot')

CONTEXT_KEY = 'chat_context_{session_id}'


class ContextManager:
    def __init__(self):
        self.window_size = getattr(settings, 'CONTEXT_WINDOW_SIZE', 10)
        self.ttl = getattr(settings, 'SESSION_TTL_SECONDS', 7200)

    def get_history(self, session_id: str) -> list[dict]:
        key = CONTEXT_KEY.format(session_id=session_id)
        raw = cache.get(key)
        if raw:
            return json.loads(raw)
        return self._load_from_db(session_id)

    def add_message(self, session_id: str, role: str, content: str):
        history = self.get_history(session_id)
        history.append({'role': role, 'content': content})
        history = history[-self.window_size:]
        key = CONTEXT_KEY.format(session_id=session_id)
        cache.set(key, json.dumps(history), timeout=self.ttl)

    def clear(self, session_id: str):
        key = CONTEXT_KEY.format(session_id=session_id)
        cache.delete(key)

    def _load_from_db(self, session_id: str) -> list[dict]:
        try:
            from orchestrator.models import Message
            messages = Message.objects.filter(
                session_id=session_id,
                role__in=['user', 'assistant']
            ).order_by('-created_at')[:self.window_size]
            history = [
                {'role': m.role, 'content': m.content}
                for m in reversed(messages)
            ]
            if history:
                key = CONTEXT_KEY.format(session_id=session_id)
                cache.set(key, json.dumps(history), timeout=self.ttl)
            return history
        except Exception as e:
            logger.warning(f'DB context load failed: {e}')
            return []
