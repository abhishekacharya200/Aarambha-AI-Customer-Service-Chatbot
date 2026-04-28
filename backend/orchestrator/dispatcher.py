import logging
from bot_tools.registry import TOOL_REGISTRY
from core.exceptions import ToolException

logger = logging.getLogger('chatbot')


class ToolDispatcher:
    def dispatch(self, tool_name: str, entities: dict, session_id: str) -> str:
        tool_fn = TOOL_REGISTRY.get(tool_name)
        if not tool_fn:
            logger.warning(f'Tool not found: {tool_name}')
            return ''
        try:
            logger.info(f'Dispatching tool: {tool_name} with entities: {entities}')
            return tool_fn(entities=entities, session_id=session_id)
        except Exception as e:
            logger.error(f'Tool {tool_name} error: {e}', exc_info=True)
            raise ToolException(f'{tool_name} failed: {e}')
