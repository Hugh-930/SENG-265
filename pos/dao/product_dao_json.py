from pos.dao.product_dao import ProductDAO

class ProductDAOJSON(ProductDAO):
    def __init__(self):
        super().__init__()
        self._products = {}
    
    def search_product(self, key):
        return self._products.get(key, None)
    
    def create_product(self, product):
        self._products[product.upc] = product
        return product
    
    def retrieve_products(self, search_string):
        list_of_products = []
        for product in self._products.values():
            if search_string in product.description:
                list_of_products.append(product)
        return list_of_products
    
    def update_product(self, key, product):
        # If the product's old UPC code is different from the new UPC code, then delete the old UPC
        if product.upc != key:
            del self._products[key]
        self._products[product.upc] = product

        return True
    
    def delete_product(self, key):
        del self._products[key]
        return True
    
    def list_products(self):
        return list(self._products.values())