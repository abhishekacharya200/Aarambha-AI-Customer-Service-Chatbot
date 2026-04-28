import logging
import time
from functools import wraps

logger = logging.getLogger('chatbot')


def log_execution_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = int((time.time() - start) * 1000)
        logger.debug(f'{func.__name__} completed in {elapsed}ms')
        return result
    return wrapper


def truncate_text(text: str, max_length: int = 500) -> str:
    return text[:max_length] + '...' if len(text) > max_length else text


def safe_json_parse(text: str) -> dict:
    import json, re
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r'\{.*\}', text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except json.JSONDecodeError:
                pass
    return {}
