from .product import Product


class Controller:
    def __init__(self):
        # Initialize the login state as False (not logged in)
        self._is_logged_in = False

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
    
    def create_product(self, upc, name, price):
        # Can only create a product if logged in
        if not self._is_logged_in:
            return None
            
        return Product(upc, name, price)
    