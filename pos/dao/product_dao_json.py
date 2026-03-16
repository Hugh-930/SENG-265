from pos.dao.product_dao import ProductDAO

class ProductDAOJSON(ProductDAO):
    def __init__(self):
        super().__init__()
        self._products = {}
    
    def search_product(self, key):
        # Return the Product object with the given key (UPC) if it exists, otherwise return None.
        return self._products.get(key, None)
    
    def create_product(self, product):
        # Add the product to the products dictionary using the product's UPC as the key.
        self._products[product.upc] = product
        return product
    
    def retrieve_products(self, search_string):
        # Return a list of Product objects whose descriptions contain the search string.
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
        # Remove the product with the given key (UPC) from the products dictionary if it exists, and return True. If the product does not exist, return False.
        del self._products[key]
        return True
    
    def list_products(self):
        # Return a list of all Product objects in the system.
        return list(self._products.values())