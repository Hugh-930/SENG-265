from .product import Product


class Controller:
    def __init__(self):
        # Initialize the login state as False (not logged in)
        self._is_logged_in = False
        self._products = {}

    def login(self, username, password):
        # Cannot login again if already logged in
        if self._is_logged_in:
            return False
            
        #  Check  credentials from controller_test.py
        if username == "user" and password == "pos2026":
            self._is_logged_in = True
            return True
            
        return False

    def logout(self):
        # Can only log out if currently logged in
        if not self._is_logged_in:
            return False
            
        self._is_logged_in = False
        return True
    
    def create_product(self, upc, description, price):
        # Can only create a product if logged in
        if not self._is_logged_in:
            return None
        
        # Cannot create a product if the UPC code already exists
        if upc in self._products:
            return None
        
        # Create a new product and add it to the products dictionary
        new_product = Product(upc, description, price)
        self._products[upc] = new_product

        return new_product
    
    def search_product(self, upc):    
        # Search for a product by its UPC code and return it if found, otherwise return None        
        searched_product = self._products.get(upc, None)
        return searched_product
    
    def retrieve_products(self, string):
        # Can only retrieve products if logged in
        if not self._is_logged_in:
            return None
        list_of_products = []
        for product in self._products.values():
            if string in product.description:
                list_of_products.append(product)
        
        # Return a list of all products in the system
        return list_of_products

    def update_product(self, old_upc, new_upc, description, price):
        # Can only update a product if logged in
        if not self._is_logged_in:
            return False
        
        if old_upc not in self._products:
            return False    
        
        # Cannot update a product if the new UPC code already exists (and is different from the old UPC)
        if new_upc in self._products and new_upc != old_upc:
            return False
        
        # Update the product's information
        updated_product = Product(new_upc, description, price)
        if new_upc != old_upc:
            del self._products[old_upc]
        self._products[new_upc] = updated_product
        return True

    def delete_product(self, upc):
        # Can only delete a product if logged in
        if not self._is_logged_in:
            return False
        
        # Cannot delete a product if the UPC code does not exist
        if upc not in self._products:
            return False
        
        # Delete the product from the products dictionary
        del self._products[upc]
        return True
    
    def list_products(self):
        # Can only list products if logged in
        if not self._is_logged_in:
            return None
        
        # Return a list of all products in the system
        return list(self._products.values())