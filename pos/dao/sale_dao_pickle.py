from .sale_dao import SaleDAO

class SaleDAOPickle(SaleDAO):
    def __init__(self, controller):
        super().__init__()
        self._controller = controller
        self._sales = {}
    
    def search_sale(self, key):
        # Return the Sale object with the given key (ID) if it exists, otherwise return None.
        return self._sales.get(key, None)
    
    def create_sale(self, sale):
        # Assign a unique ID to the sale and add it to the sales dictionary.
        sale.id = self._controller._next_sale_id
        self._controller._next_sale_id += 1 
        self._sales[sale.id] = sale
        return sale

    def list_sales(self):
        # Return a list of all sales in the system.
        return list(self._sales.values())