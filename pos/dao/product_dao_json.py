from pos.dao.product_dao import product_dao
from product import Product

class product_dao_json(product_dao):
    def __init__(self):
        self._products = {}
    
    def search_product(self, code):
        return self._products.get(code, None)
    
    def create_product(self, code, name, price):
        new_product = Product(code, name, price)
        self._products[code] = new_product
        return new_product