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
    
    def retrieve_products(self, string):
        list_of_products = []
        for product in self._products.values():
            if string in product.description:
                list_of_products.append(product)
        return list_of_products
    
    def update_product(self, old_upc, new_upc, description, price):
        updated_product = Product(new_upc, description, price)
        if new_upc != old_upc:
            del self._products[old_upc]
        self._products[new_upc] = updated_product

        return True
    
    def delete_product(self, upc):
        del self._products[upc]
        return True