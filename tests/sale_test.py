import unittest
import sys
sys.path.insert(0, 'pos')
from unittest.mock import Mock
from sale import Sale
from sale_line_item import SaleLineItem


class TestSale(unittest.TestCase):
    def setUp(self):
        self.sale = Sale()
        self.mock_controller = Mock()
        self.mock_controller.get_product_description.return_value = "Milk"

    def test_search_sale_line_item(self):
        item = SaleLineItem(1, 2, 4.99, "123")
        self.sale.add_sale_line_item(item)
        found = self.sale.search_sale_line_item(1)
        self.assertEqual(found, item)

    def test_create_add_sale_line_item(self):
        item = self.sale.create_sale_line_item(2, 4.99, "123")
        self.assertEqual(item.code, 1)
        self.sale.add_sale_line_item(item)
        stored = self.sale.search_sale_line_item(1)
        self.assertEqual(stored, item)

    def test_finish_computes_totals_correctly(self):
        item1 = SaleLineItem(1, 2, 4.99, "123")
        item2 = SaleLineItem(2, 1, 5.00, "456")
        self.sale.add_sale_line_item(item1)
        self.sale.add_sale_line_item(item2)
        self.sale.finish(42, self.mock_controller)
        self.assertEqual(self.sale.id, 42)
        self.assertEqual(self.sale.total, 14.98)
        self.assertEqual(self.sale.gst, 0.75)
        self.assertEqual(self.sale.pst, 1.05)
        self.assertEqual(self.sale.customer_total, 16.78)

    def test_print_line_item(self):
        item = SaleLineItem(1, 2, 4.99, "123")
        result = self.sale.print_sale_line_item(item, self.mock_controller)
        self.assertEqual(result, "Milk qty:2 unit:4.99 total:9.98")

    def test_print_all_line_items(self):
        item1 = SaleLineItem(1, 2, 4.99, "123")
        item2 = SaleLineItem(2, 1, 5.00, "456")
        self.sale.add_sale_line_item(item1)
        self.sale.add_sale_line_item(item2)
        result = self.sale.print_all_sale_line_items(self.mock_controller)
        self.assertIn("---- Sale Line Items ----", result)
        self.assertIn("Milk qty:2 unit:4.99 total:9.98", result)
