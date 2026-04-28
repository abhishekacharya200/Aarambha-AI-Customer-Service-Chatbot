from .fetch_order import FetchOrderTool
from .search_faq import SearchFAQTool
from .escalate_human import EscalateHumanTool

TOOL_REGISTRY: dict = {
    'fetch_order': FetchOrderTool(),
    'search_faq': SearchFAQTool(),
    'escalate_human': EscalateHumanTool(),
}
