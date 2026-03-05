from .product import Product
from .sale import Sale

class Controller:
    def __init__(self):
        # Initialize the login state as False (not logged in)
        self._is_logged_in = False
        self._products = {}
        self._sales = {}           # sale_id -> Sale  
        self._current_sale = None  
        self._next_sale_id = 1     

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
    
# US9 – Retrieve product description
def get_product_description(self, upc):
    """Returns the description of the product with the given UPC, or None."""
    product = self._products.get(upc, None)
    if product is None:
        return None
    return product.description

# US10 – Retrieve product price
def get_product_price(self, upc):
    """Returns the current price of the product with the given UPC, or None."""
    product = self._products.get(upc, None)
    if product is None:
        return None
    return product.current_price

# US11 – Search sale by ID
def search_sale(self, sale_id):
    """Returns the sale with the given ID, or None if not found."""
    return self._sales.get(sale_id, None)

# US12 – List all sales
def list_sales(self):
    """Returns a list of all finished sales."""
    if not self._is_logged_in:
        return None
    return list(self._sales.values())

# US13 – Initiate a new current sale
def initiate_sale(self):
    """Creates a new Sale and sets it as the current sale."""
    self._current_sale = Sale()

# US14 – Cancel the current sale
def cancel_current_sale(self):
    """Unsets the current sale without saving it."""
    self._current_sale = None

# US15 – Search sale line item in current sale
def search_sale_line_item(self, code):
    """Delegates line item search to the current sale."""
    if self._current_sale is None:
        return None
    return self._current_sale.search_sale_line_item(code)

# US16/17 – Add a new sale line item to the current sale
def add_sale_line_item(self, quantity, upc):
    """Creates a new SaleLineItem (with price from product) and adds it to current sale."""
    price = self.get_product_price(upc)
    item = self._current_sale.create_sale_line_item(quantity, upc, price)
    self._current_sale.add_sale_line_item(item)
    return item

# US18 – Finish the current sale
def finish_current_sale(self):
    """Finalizes the current sale, stores it, and clears current sale."""
    self._current_sale.finish(self._next_sale_id, self)
    self._sales[self._next_sale_id] = self._current_sale
    self._next_sale_id += 1
    self._current_sale = None

# US21 – Print receipt for a finished sale
def print_sale_receipt(self, sale_id):
    """Returns the stored receipt string for a finished sale."""
    sale = self.search_sale(sale_id)
    if sale is None:
        return None
    return sale.sale_receipt