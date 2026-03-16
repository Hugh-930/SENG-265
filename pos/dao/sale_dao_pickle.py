from .sale_dao import SaleDAO

class SaleDAOPickle(SaleDAO):
    def __init__(self, controller):
        super().__init__()
        self._controller = controller
        self._sales = {}
    
    def search_sale(self, key):
        return self._sales.get(key, None)
    
    def create_sale(self, sale):
        sale.id = self._controller._next_sale_id
        self._controller._next_sale_id += 1 
        self._sales[sale.id] = sale
        return sale

    def list_sales(self):
        return list(self._sales.values())