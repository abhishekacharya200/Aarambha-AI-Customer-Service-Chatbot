import logging
import time
from django.conf import settings
from core.exceptions import GeminiException

logger = logging.getLogger('chatbot')

MAX_RETRIES = 3
RETRY_DELAY = 1.0


class GeminiClient:
    _global_disabled_until = 0.0

    def __init__(self):
        try:
            from google import genai
            self._client = genai.Client(api_key=settings.GEMINI_API_KEY)
            self._use_new_sdk = True
        except Exception:
            import google.generativeai as genai
            genai.configure(api_key=settings.GEMINI_API_KEY)
            self._genai = genai
            self._use_new_sdk = False

    def generate(self, system_prompt: str, user_prompt: str, temperature: float = 0.7) -> str:
        if time.time() < self.__class__._global_disabled_until:
            raise GeminiException('Gemini temporarily disabled due to recent model availability errors')

        for attempt in range(MAX_RETRIES):
            try:
                if self._use_new_sdk:
                    from google.genai import types
                    response = self._client.models.generate_content(
                        model=settings.GEMINI_MODEL,
                        contents=user_prompt,
                        config=types.GenerateContentConfig(
                            system_instruction=system_prompt,
                            temperature=temperature,
                            max_output_tokens=512,
                        ),
                    )
                    return response.text.strip()
                else:
                    model = self._genai.GenerativeModel(
                        model_name=settings.GEMINI_MODEL,
                        system_instruction=system_prompt,
                    )
                    response = model.generate_content(
                        user_prompt,
                        generation_config={
                            'temperature': temperature,
                            'max_output_tokens': 512,
                        },
                    )
                    return response.text.strip()
            except Exception as e:
                error_text = str(e).lower()
                logger.warning(f'Gemini attempt {attempt + 1} failed: {e}')

                if '404' in error_text or 'not found' in error_text:
                    self.__class__._global_disabled_until = time.time() + 600
                    raise GeminiException(f'Gemini model unavailable: {e}')

                if attempt < MAX_RETRIES - 1:
                    time.sleep(RETRY_DELAY * (attempt + 1))
                else:
                    raise GeminiException(f'Gemini failed after {MAX_RETRIES} attempts: {e}')
        return ''
