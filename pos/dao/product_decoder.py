import json
from pos.product import Product

class ProductDecoder(json.JSONDecoder):
    def __init__(self, *args, **kwargs):
        super().__init__(object_hook=self._decode, *args, **kwargs)

    def _decode(self, d):
        # if the __type__ is Product, it returns a Product object with the corresponding attributes
        if d.get("__type__") == "Product":
            return Product(d["upc"], d["description"], d["current_price"])
        return d
