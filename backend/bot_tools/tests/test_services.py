from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import patch

from django.db import DatabaseError
from django.test import SimpleTestCase

from bot_tools.fetch_order import FetchOrderTool


class FetchOrderToolIntegrationTests(SimpleTestCase):
	def setUp(self):
		self.tool = FetchOrderTool()

	@patch('bot_tools.fetch_order.StoreOrderStatusHistory.objects')
	@patch('bot_tools.fetch_order.StoreOrder.objects')
	def test_fetches_order_from_mocked_orders_db(self, order_objects, history_objects):
		order = SimpleNamespace(
			id=12345,
			status='SHIPPED',
			grand_total=Decimal('1499.50'),
			shipping_fee=Decimal('120.00'),
			rejection_reason=None,
		)
		latest_history = SimpleNamespace(note='Packed and handed over to courier')

		order_objects.using.return_value.filter.return_value.first.return_value = order
		history_objects.using.return_value.filter.return_value.order_by.return_value.first.return_value = latest_history

		reply = self.tool.run({'order_id': '12345'}, 'session-1')

		self.assertIn('Order #12345 is shipped.', reply)
		self.assertIn('Total: Rs 1499.50 (Shipping: Rs 120.00).', reply)
		self.assertIn('Latest update: Packed and handed over to courier', reply)
		order_objects.using.assert_called_once_with('orders_db')

	@patch('bot_tools.fetch_order.StoreOrder.objects')
	def test_falls_back_when_orders_db_lookup_fails(self, order_objects):
		order_objects.using.side_effect = DatabaseError('connection refused')

		reply = self.tool.run({'order_id': '12345'}, 'session-1')

		self.assertEqual(reply, 'Order #12345 shipped on Apr 25 and arrives by Apr 29.')

	def test_rejects_non_numeric_order_id(self):
		reply = self.tool.run({'order_id': 'ORD-12345'}, 'session-1')

		self.assertEqual(reply, 'Please share a numeric order ID (example: 12345).')
