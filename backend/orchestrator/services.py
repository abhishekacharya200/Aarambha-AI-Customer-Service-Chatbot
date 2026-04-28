import logging
from gateway.models import Session
from orchestrator.models import Message
from orchestrator.context import ContextManager
from orchestrator.router import IntentRouter
from orchestrator.dispatcher import ToolDispatcher
from nlu.services import NLUService
from response_gen.services import ResponseService
from core.exceptions import ChatbotException

logger = logging.getLogger('chatbot')

FALLBACK_REPLY = (
    "I'm sorry, I couldn't process your request right now. "
    "Would you like me to connect you with a human agent?"
)


class ChatService:
    def __init__(self):
        self.context_manager = ContextManager()
        self.nlu = NLUService()
        self.router = IntentRouter()
        self.dispatcher = ToolDispatcher()
        self.response_service = ResponseService()

    def process(self, session: Session, message: str) -> dict:
        session_id = str(session.id)
        tool_calls = []
        escalated = False

        history = self.context_manager.get_history(session_id)
        self.context_manager.add_message(session_id, 'user', message)
        Message.objects.create(session=session, role='user', content=message)

        try:
            nlu_result = self.nlu.classify(message, history)
            logger.info(f'Intent: {nlu_result.intent} | Entities: {nlu_result.entities}')

            tool_name = self.router.route(nlu_result)
            tool_result = ''

            if tool_name:
                entities = nlu_result.entities
                # FAQ intent often has no extracted query entity, but the raw message is the query
                if nlu_result.intent == 'FAQ' and not entities.get('query'):
                    entities = {**entities, 'query': message}

                tool_result = self.dispatcher.dispatch(
                    tool_name=tool_name,
                    entities=entities,
                    session_id=session_id,
                )
                tool_calls.append({
                    'name': tool_name,
                    'entities': entities,
                    'result': tool_result,
                })

            if nlu_result.intent == 'Escalate':
                escalated = True

            reply = self.response_service.generate(
                message=message,
                history=history,
                intent=nlu_result.intent,
                tool_result=tool_result,
            )

        except ChatbotException as e:
            logger.error(f'Chatbot processing error: {e}')
            reply = FALLBACK_REPLY
            nlu_result = type('obj', (object,), {'intent': 'OutOfScope', 'entities': {}})()

        self.context_manager.add_message(session_id, 'assistant', reply)
        Message.objects.create(
            session=session,
            role='assistant',
            content=reply,
            intent=nlu_result.intent,
            entities=nlu_result.entities,
            tool_calls=tool_calls,
        )

        return {
            'reply': reply,
            'intent': nlu_result.intent,
            'entities': nlu_result.entities,
            'tool_calls': tool_calls,
            'escalated': escalated,
        }
