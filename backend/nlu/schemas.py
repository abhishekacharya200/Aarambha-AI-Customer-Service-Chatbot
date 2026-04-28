from dataclasses import dataclass, field


VALID_INTENTS = [
    'TrackOrder',
    'CancelOrder',
    'RefundRequest',
    'FAQ',
    'Escalate',
    'Greeting',
    'OutOfScope',
]


@dataclass
class NLUResult:
    intent: str = 'OutOfScope'
    entities: dict = field(default_factory=dict)
    confidence: float = 0.0

    def is_valid_intent(self) -> bool:
        return self.intent in VALID_INTENTS
