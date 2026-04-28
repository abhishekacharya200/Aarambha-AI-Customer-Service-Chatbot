import logging
from .base import BaseTool

logger = logging.getLogger('chatbot')


class EscalateHumanTool(BaseTool):
    name = 'escalate_human'
    description = 'Create a support ticket and hand off to a human agent'

    def run(self, entities: dict, session_id: str) -> str:
        try:
            from bot_tools.models import EscalationTicket
            from gateway.models import Session
            session = Session.objects.get(id=session_id)
            reason = entities.get('reason', 'User requested human agent')
            ticket = EscalationTicket.objects.create(session=session, reason=reason)
            logger.info(f'Escalation ticket created: {ticket.id}')
            return f'Ticket #{ticket.id} created. A human agent will reach out shortly.'
        except Exception as e:
            logger.error(f'Escalation failed: {e}')
            return 'I\'ll connect you with a human agent shortly.'
