import logging
from django.db import DatabaseError
from .base import BaseTool
from gateway.models import StoreOrder, StoreOrderStatusHistory

logger = logging.getLogger('chatbot')


class FetchOrderTool(BaseTool):
    name = 'fetch_order'
    description = 'Fetch order status by order ID'

    def run(self, entities: dict, session_id: str) -> str:
        order_id = entities.get('order_id', '').strip()
        if not order_id:
            return 'No order ID was provided. Could you share your order number?'

        # External store schema uses bigint primary key for orders.
        if not order_id.isdigit():
            return 'Please share a numeric order ID (example: 12345).'

        order_pk = int(order_id)

        try:
            order = StoreOrder.objects.using('orders_db').filter(id=order_pk).first()
        except DatabaseError as exc:
            logger.warning(f'orders_db lookup failed: {exc}')
            order = None

        if order:
            return self._format_order_response(order)

        # Fallback for local demo mode if orders_db is unavailable or no match is found.
        mock_orders = {
            '12345': 'Order #12345 shipped on Apr 25 and arrives by Apr 29.',
            '99999': 'Order #99999 is still being processed.',
        }
        result = mock_orders.get(order_id)
        if result:
            return result

        logger.info(f'Order not found: {order_id}')
        return f"I couldn't find order #{order_id}. Please double-check the number."

    def _format_order_response(self, order: StoreOrder) -> str:
        status_map = {
            'PENDING': 'pending confirmation',
            'CONFIRMED': 'confirmed',
            'PROCESSING': 'being processed',
            'SHIPPED': 'shipped',
            'DELIVERED': 'delivered',
            'REJECTED': 'rejected',
            'CANCELLED': 'cancelled',
        }

        status_label = status_map.get(order.status.upper(), order.status.lower())
        summary = (
            f'Order #{order.id} is {status_label}. '
            f'Total: Rs {order.grand_total} (Shipping: Rs {order.shipping_fee}).'
        )

        try:
            latest = (
                StoreOrderStatusHistory.objects.using('orders_db')
                .filter(order_id=order.id)
                .order_by('-created_at')
                .first()
            )
        except DatabaseError as exc:
            logger.warning(f'orders_db history lookup failed: {exc}')
            latest = None

        if latest and latest.note:
            summary += f' Latest update: {latest.note.strip()}'

        if order.status.upper() == 'REJECTED' and order.rejection_reason:
            summary += f' Reason: {order.rejection_reason.strip()}'

        return summary
