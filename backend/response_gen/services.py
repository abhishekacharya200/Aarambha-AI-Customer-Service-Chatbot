import logging
from .client import GeminiClient
from .builder import PromptBuilder

logger = logging.getLogger('chatbot')

GREETING_REPLIES = {
    'Greeting': "Hello! I'm here to help with your orders, returns, and any questions. What can I do for you today?",
}


class ResponseService:
    def __init__(self):
        self.client = GeminiClient()
        self.builder = PromptBuilder()

    def generate(
        self,
        message: str,
        history: list[dict],
        intent: str,
        tool_result: str = '',
    ) -> str:
        if intent in GREETING_REPLIES and not tool_result:
            return GREETING_REPLIES[intent]

        system_prompt, user_prompt = self.builder.build_response_prompt(
            message=message,
            history=history,
            intent=intent,
            tool_result=tool_result,
        )

        try:
            return self.client.generate(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                temperature=0.7,
            )
        except Exception as e:
            logger.error(f'Response generation failed: {e}')
            return self._fallback_response(intent=intent, tool_result=tool_result)

    def _fallback_response(self, intent: str, tool_result: str) -> str:
        if tool_result:
            return tool_result
        if intent == 'Escalate':
            return 'I can connect you to a human support agent right away.'
        if intent == 'FAQ':
            return 'I can help with shipping, returns, and order questions. Could you share a bit more detail?'
        if intent == 'OutOfScope':
            return "I can help with orders, returns, refunds, and support requests."
        return "I can help with that. Could you share your order number for a precise update?"
