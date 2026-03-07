import unittest
import sys
sys.path.insert(0, 'pos')
from sale_line_item import SaleLineItem


class TestSaleLineItem(unittest.TestCase):
    def test_eq(self):
        item1 = SaleLineItem(1, 2, 4.99, "123")
        item2 = SaleLineItem(1, 2, 4.99, "123")
        item3 = SaleLineItem(2, 1, 3.99, "456")
        self.assertEqual(item1, item2)
        self.assertNotEqual(item1, item3)

    def test_subtotal(self):
        item = SaleLineItem(1, 3, 2.50, "123")
        self.assertEqual(item.get_subtotal(), 7.50)

    def test_str(self):
        item = SaleLineItem(1, 2, 4.99, "123")
        self.assertEqual(str(item), "1 upc:123 qty:2 unit:4.99 subtotal:9.98")
