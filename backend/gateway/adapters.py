import logging

logger = logging.getLogger('chatbot')


class TelegramAdapter:
    def normalize(self, data: dict) -> dict | None:
        try:
            msg = data.get('message', {})
            return {
                'user_id': msg['from']['id'],
                'chat_id': msg['chat']['id'],
                'message': msg.get('text', ''),
            }
        except (KeyError, TypeError):
            logger.warning(f'Could not parse Telegram payload: {data}')
            return None

    def send_reply(self, chat_id: int, text: str):
        import requests
        from django.conf import settings
        token = getattr(settings, 'TELEGRAM_BOT_TOKEN', '')
        if not token:
            logger.warning('TELEGRAM_BOT_TOKEN not set')
            return
        url = f'https://api.telegram.org/bot{token}/sendMessage'
        requests.post(url, json={'chat_id': chat_id, 'text': text}, timeout=10)


class WhatsAppAdapter:
    def normalize(self, data: dict) -> dict | None:
        try:
            entry = data['entry'][0]['changes'][0]['value']
            msg = entry['messages'][0]
            return {
                'from': msg['from'],
                'message': msg['text']['body'],
            }
        except (KeyError, IndexError, TypeError):
            logger.warning(f'Could not parse WhatsApp payload: {data}')
            return None

    def send_reply(self, to: str, text: str):
        import requests
        from django.conf import settings
        token = getattr(settings, 'WHATSAPP_TOKEN', '')
        phone_id = getattr(settings, 'WHATSAPP_PHONE_ID', '')
        if not token:
            logger.warning('WHATSAPP_TOKEN not set')
            return
        url = f'https://graph.facebook.com/v18.0/{phone_id}/messages'
        headers = {'Authorization': f'Bearer {token}'}
        payload = {
            'messaging_product': 'whatsapp',
            'to': to,
            'type': 'text',
            'text': {'body': text},
        }
        requests.post(url, json=payload, headers=headers, timeout=10)
