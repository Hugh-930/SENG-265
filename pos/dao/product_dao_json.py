import json
import os
from pos.dao.product_dao import ProductDAO
from pos.dao.product_encoder import ProductEncoder
from pos.dao.product_decoder import ProductDecoder
from pos.configuration import Configuration

class ProductDAOJSON(ProductDAO):
    def __init__(self):
        # initialize the product dictionary and load from file if autosave is enabled
        super().__init__()
        self._products = {}
        self.autosave = Configuration.autosave
        if self.autosave:
            self._load_from_file()

    def _load_from_file(self):
        # load the products from a JSON file using the ProductDecoder
        path = Configuration.products_file
        if not os.path.exists(path):
            return
        with open(path, "r") as f:
            products_list = json.load(f, cls=ProductDecoder)
        self._products = {p.upc: p for p in products_list}

    def _save_to_file(self):
        # save the products to a JSON file using the ProductEncoder
        path = Configuration.products_file
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            json.dump(list(self._products.values()), f, cls=ProductEncoder)

    def search_product(self, key):
        # search product by upc
        return self._products.get(key, None)

    def create_product(self, product):
        # add new product
        self._products[product.upc] = product
        if self.autosave:
            self._save_to_file()
        return product

    def retrieve_products(self, search_string):
        # search products by string and return a list of product that match the string
        result = []
        for product in self._products.values():
            if search_string in product.description:
                result.append(product)
        return result

    def update_product(self, key, product):
        # if the current upc is different from the key, delete the old product and update with the new one
        if product.upc != key:
            del self._products[key]
        self._products[product.upc] = product
        if self.autosave:
            self._save_to_file()
        return True

    def delete_product(self, key):
        # delete the product according to the key
        del self._products[key]
        if self.autosave:
            self._save_to_file()
        return True

    def list_products(self):
        return list(self._products.values())
