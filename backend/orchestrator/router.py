from nlu.schemas import NLUResult

INTENT_TOOL_MAP = {
    'TrackOrder': 'fetch_order',
    'CancelOrder': 'fetch_order',
    'RefundRequest': 'fetch_order',
    'FAQ': 'search_faq',
    'Escalate': 'escalate_human',
    'Greeting': None,
    'OutOfScope': None,
}


class IntentRouter:
    def route(self, nlu_result: NLUResult) -> str | None:
        return INTENT_TOOL_MAP.get(nlu_result.intent)
