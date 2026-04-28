import logging
import re
import time
from django.conf import settings
from .schemas import NLUResult, VALID_INTENTS
from .prompts import NLU_SYSTEM_PROMPT
from core.utils import safe_json_parse

logger = logging.getLogger('chatbot')


class NLUService:
    _global_llm_disabled_until = 0.0

    def __init__(self):
        try:
            from google import genai
            self._client = genai.Client(api_key=settings.GEMINI_API_KEY)
            self._use_new_sdk = True
        except Exception:
            import google.generativeai as genai
            genai.configure(api_key=settings.GEMINI_API_KEY)
            self.model = genai.GenerativeModel(
                model_name=settings.GEMINI_MODEL,
                system_instruction=NLU_SYSTEM_PROMPT,
            )
            self._use_new_sdk = False

    def classify(self, message: str, history: list[dict]) -> NLUResult:
        heuristic_result = self._heuristic_classify(message)
        if heuristic_result.intent != 'OutOfScope':
            return heuristic_result

        # If Gemini model is known unavailable, skip expensive retries and rely on heuristics.
        if time.time() < self.__class__._global_llm_disabled_until:
            return heuristic_result

        prompt = self._build_prompt(message, history)
        try:
            if self._use_new_sdk:
                from google.genai import types
                response = self._client.models.generate_content(
                    model=settings.GEMINI_MODEL,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=NLU_SYSTEM_PROMPT,
                        temperature=0.1,
                        max_output_tokens=256,
                    ),
                )
                raw = response.text.strip()
            else:
                response = self.model.generate_content(
                    prompt,
                    generation_config={'temperature': 0.1, 'max_output_tokens': 256},
                )
                raw = response.text.strip()
            logger.debug(f'NLU raw output: {raw}')
            return self._parse(raw)
        except Exception as e:
            error_text = str(e).lower()
            if '404' in error_text or 'not found' in error_text:
                self.__class__._global_llm_disabled_until = time.time() + 600
            logger.warning(f'NLU classify fallback activated: {e}')
            return self._heuristic_classify(message)

    def _build_prompt(self, message: str, history: list[dict]) -> str:
        lines = []
        for turn in history[-4:]:
            role = 'User' if turn['role'] == 'user' else 'Assistant'
            lines.append(f'{role}: {turn["content"]}')
        lines.append(f'User: {message}')
        return '\n'.join(lines)

    def _parse(self, raw: str) -> NLUResult:
        data = safe_json_parse(raw)
        intent = data.get('intent', 'OutOfScope')
        if intent not in VALID_INTENTS:
            intent = 'OutOfScope'
        return NLUResult(
            intent=intent,
            entities=data.get('entities', {}),
            confidence=float(data.get('confidence', 0.5)),
        )

    def _heuristic_classify(self, message: str) -> NLUResult:
        text = message.lower()
        tokens = set(re.findall(r"[a-z']+", text))
        entities = {}

        order_match = re.search(r'\b\d{1,12}\b', text)
        if order_match:
            entities['order_id'] = order_match.group(0)

        if (
            'hello' in tokens
            or 'hi' in tokens
            or 'hey' in tokens
            or 'good morning' in text
            or 'good evening' in text
        ):
            return NLUResult(intent='Greeting', entities=entities, confidence=0.7)

        if any(word in text for word in ['human', 'agent', 'representative', 'person', 'escalate']):
            entities.setdefault('reason', 'User requested human support')
            return NLUResult(intent='Escalate', entities=entities, confidence=0.85)

        if any(word in text for word in ['where is my order', 'track', 'tracking', 'status']) or 'order' in text:
            return NLUResult(intent='TrackOrder', entities=entities, confidence=0.8)

        if any(word in text for word in ['cancel', 'cancellation']):
            return NLUResult(intent='CancelOrder', entities=entities, confidence=0.8)

        if any(word in text for word in ['refund', 'return', 'money back']):
            return NLUResult(intent='RefundRequest', entities=entities, confidence=0.8)

        if any(word in text for word in ['how', 'what', 'when', 'policy', 'shipping', 'delivery']):
            return NLUResult(intent='FAQ', entities=entities, confidence=0.7)

        if any(word in text for word in ['sell', 'have', 'stock', 'available', 'carry', 'offer', 'product', 'item']):
            return NLUResult(intent='FAQ', entities=entities, confidence=0.7)

        if any(word in text for word in ['shampoo', 'diaper', 'brush', 'cleaning', 'plastic', 'mask', 'baby']):
            return NLUResult(intent='FAQ', entities=entities, confidence=0.7)

        if any(word in text for word in ['payment', 'paisa', 'money', 'COD','payment methods']):
            return NLUResult(intent='FAQ', entities=entities, confidence=0.7)
        if any(word in text for word in [ 'shop location', 'shop district', 'where are you located', 'where is your store']):
            return NLUResult(intent='FAQ', entities=entities, confidence=0.7)

        return NLUResult(intent='OutOfScope', entities=entities, confidence=0.5)
