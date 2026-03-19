import hashlib
from .product import Product
from .sale import Sale
from .dao.product_dao_json import ProductDAOJSON
from .dao.sale_dao_pickle import SaleDAOPickle

from pos.exception.invalid_login_exception import InvalidLoginException
from pos.exception.duplicate_login_exception import DuplicateLoginException
from pos.exception.invalid_logout_exception import InvalidLogoutException
from pos.exception.illegal_access_exception import IllegalAccessException
from pos.exception.illegal_operation_exception import IllegalOperationException
from pos.exception.no_current_sale_exception import NoCurrentSaleException
from pos.exception.invalid_product_exception import InvalidProductException

class Controller:
    def __init__(self, autosave=False):
        from pos.configuration import Configuration
        self.autosave = Configuration.autosave
        self._is_logged_in = False
        self._next_sale_id = 1          # set BEFORE creating DAOs
        self._current_sale = None
        self._products = ProductDAOJSON()
        self._sales = SaleDAOPickle(self)   # this may update _next_sale_id via _load_from_file



    def get_password_hash(self, password):
        #Creates a SHA-256 hash digest of the password.
        return hashlib.sha256(password.encode('utf-8')).hexdigest()

    def login(self, username, password):
        with open("pos/records/users.txt", "r") as user_file:
            user = {}
            for line in user_file:
                user_info = line.strip().split(",")
                user[user_info[0]] = user_info[1]
        # Cannot login again if already logged in
        if self._is_logged_in:
            raise DuplicateLoginException("cannot login again while still logged in")

        # Check credentials from controller_test.py
        if user.get(username) == self.get_password_hash(password):
            self._is_logged_in = True
            return True

        raise InvalidLoginException("login in with incorrect username or password")

    def logout(self):
        # Can only log out if currently logged in
        if not self._is_logged_in:
            raise InvalidLogoutException("log out only after being logged in")

        self._is_logged_in = False
        return True

    def create_product(self, upc, description, price):
        # Can only create a product if logged in
        if not self._is_logged_in:
            raise IllegalAccessException("cannot create product without logging in")

        # Cannot create a product if the UPC code already exists
        if self._products.search_product(upc) is not None:
            raise IllegalOperationException("cannot create product with same upc that is already registered")

        new_product = Product(upc, description, price)
        return self._products.create_product(new_product)

    def search_product(self, upc):
        if not self._is_logged_in:
            raise IllegalAccessException("cannot search for product without logging in")
        # Search for a product by its UPC code
        return self._products.search_product(upc)

    def retrieve_products(self, string):
        # Can only retrieve products if logged in
        if not self._is_logged_in:
            raise IllegalAccessException("cannot retrieve products without logging in")

        # Retrieve a list of products whose description contains the given string
        return self._products.retrieve_products(string)

    def update_product(self, old_upc, new_upc, description, price):
        # Can only update a product if logged in
        if not self._is_logged_in:
            raise IllegalAccessException("cannot update product without logging in")

        if self._products.search_product(old_upc) is None:
            raise IllegalOperationException("cannot update product when there are no products in the system")

        # Cannot update if new UPC exists and is different from old UPC
        if self._products.search_product(new_upc) is not None and new_upc != old_upc:
            raise IllegalOperationException("cannot update product with UPC that already exists")

        # Update the product with the given UPC code to have the new UPC code, description, and price
        updated_product = Product(new_upc, description, price)
        return self._products.update_product(old_upc, updated_product)

    def delete_product(self, upc):
        # Can only delete a product if logged in
        if not self._is_logged_in:
            raise IllegalAccessException("cannot delete product without logging in")

        # Cannot delete a product that does not exist
        if self._products.search_product(upc) is None:
            raise IllegalOperationException("cannot delete product that does not exist")

        # Delete the product with the given UPC code from the products dictionary
        return self._products.delete_product(upc)

    def list_products(self):
        # Can only list products if logged in
        if not self._is_logged_in:
            raise IllegalAccessException("cannot list products without logging in")
        
        return self._products.list_products()

    # US9 – Retrieve product description
    def get_product_description(self, upc):
        product = self._products.search_product(upc)
        if product is None:
            raise InvalidProductException("cannot retrieve product description with invalid product UPC")
        return product.description

    # US10 – Retrieve product price
    def get_product_price(self, upc):
        product = self._products.search_product(upc)
        if product is None:
            raise InvalidProductException("cannot retrieve product price with invalid product UPC")
        return product.current_price

    # US11 – Search sale by ID
    def search_sale(self, sale_id):
    
        if not self._is_logged_in:
            raise IllegalAccessException("cannot search for sale without logging in")
        return self._sales.search_sale(sale_id)

    # US12 – List all sales
    def list_sales(self):
    
        if not self._is_logged_in:
            raise IllegalAccessException("cannot list sales without logging in")
        return self._sales.list_sales()
    
    def get_current_sale(self):
        if not self._is_logged_in:
            raise IllegalAccessException("cannot retrieve current sale without logging in")
        return self._current_sale

    # Helper used by tests to insert a Sale
    def add_sale(self, sale):
        return self._sales.create_sale(sale)
        
    # US13 – Initiate a new current sale
    def initiate_sale(self):
        if not self._is_logged_in:
            raise IllegalAccessException("cannot initiate sale without logging in")
        # cannot initiate sale if there is a current sale in progress
        if self._current_sale is not None:
            raise IllegalOperationException("cannot initiate sale when there is already a current sale in progress")
        self._current_sale = Sale()
        return True

    # US14 – Cancel the current sale
    def cancel_current_sale(self):
        if not self._is_logged_in:
            raise IllegalAccessException("cannot cancel sale without logging in")
    # cannot cancel sale without initiating it first
        if self._current_sale is None:
            raise NoCurrentSaleException("cannot cancel sale without initiating it first")
        self._current_sale = None
        return True

    # US15 – Search sale line item in current sale
    def search_sale_line_item(self, code):
        if not self._is_logged_in or self._current_sale is None:
            raise NoCurrentSaleException("cannot search for sale line item without logging in and initiating a sale")
        return self._current_sale.search_sale_line_item(code)

    # US16/17 – Add a new sale line item to the current sale
    def add_new_sale_line_item(self, quantity, upc):
        if not self._is_logged_in:
            raise IllegalAccessException("cannot add sale line item without logging in and initiating a sale")
        if self._current_sale is None:
            raise NoCurrentSaleException("cannot add sale line item without logging in and initiating a sale")
        price = self.get_product_price(upc)
        if price is None:
            raise InvalidProductException("cannot add sale line item with invalid product UPC")
        item = self._current_sale.create_sale_line_item(quantity, price, upc)
        self._current_sale.add_sale_line_item(item)
        return item
    
    def create_sale_line_item(self, quantity, price, upc):  
        if not self._is_logged_in:
            raise IllegalAccessException("cannot create sale line item without logging in and initiating a sale")
        if self._current_sale is None:
            raise NoCurrentSaleException("cannot create sale line item without logging in and initiating a sale")
        
        return self._current_sale.create_sale_line_item(quantity, price, upc)

    
    # US18 – Finish the current sale
    def finish_current_sale(self):
        if not self._is_logged_in:
            raise IllegalAccessException("cannot finish sale without logging in")
        if self._current_sale is None:
            raise NoCurrentSaleException("cannot finish sale without initiating it first")
        if self._current_sale.get_number_sale_line_items() == 0:
            raise IllegalOperationException("cannot finish sale without adding any sale line items")
        self._current_sale.finish(self._next_sale_id, self)
        self._next_sale_id += 1
        finished_sale = self._sales.create_sale(self._current_sale)
        self._current_sale = None
        return finished_sale


    def get_number_sales(self):
        """Helper for tests to check number of sales in the controller."""
        return len(self._sales.list_sales())
    
    # US21 – Print receipt for a finished sale
    def print_sale_receipt(self):
        if not self._is_logged_in:
            raise IllegalAccessException("cannot print sale receipt without logging in")
        if self._current_sale is None:
            raise NoCurrentSaleException("cannot print sale receipt without initiating a sale first")
        if self._current_sale.get_number_sale_line_items() == 0:
            return None
        return self._current_sale.get_sale_receipt()

    def print_sale_line_item(self, code):
        if not self._is_logged_in:
            raise IllegalAccessException("cannot print sale line item without logging in")
        if self._current_sale is None:
            raise NoCurrentSaleException("cannot print sale line item without initiating a sale first")
        item = self._current_sale.search_sale_line_item(code)
        if item is None:
            return None
        return self._current_sale.print_sale_line_item(item, self)

    def print_sale_line_items(self):
        if not self._is_logged_in:
            raise IllegalAccessException("cannot print sale line items without logging in")
        if self._current_sale is None:
            raise NoCurrentSaleException("cannot print sale line items without initiating a sale first")
        if self._current_sale.get_number_sale_line_items() == 0:
            return None
        return self._current_sale.print_all_sale_line_items(self)
        
