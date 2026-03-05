import unittest
import sys
sys.path.insert(0, 'pos')
from product import Product


class TestProduct(unittest.TestCase):
    def test_eq(self):
        p1 = Product("123", "Milk", 2.99)
        p2 = Product("123", "Milk", 2.99)
        p3 = Product("456", "Bread", 1.49)
        self.assertEqual(p1, p2)
        self.assertNotEqual(p1, p3)

    def test_str(self):
        p = Product("123", "Milk", 2.99)
        self.assertEqual(str(p), "123 Milk 2.99")

    def test_repr(self):
        p = Product("123", "Milk", 2.99)
        self.assertEqual(repr(p), "Product('123', 'Milk', 2.99)")
