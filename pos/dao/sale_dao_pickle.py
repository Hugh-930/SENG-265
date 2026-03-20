import pickle
import os
from pos.dao.sale_dao import SaleDAO
from pos.configuration import Configuration

class SaleDAOPickle(SaleDAO):
    def __init__(self, controller):
        # initialize the sale dictionary and load from file if autosave is enabled
        super().__init__()
        self._controller = controller
        self._sales = {}
        self.autosave = Configuration.autosave
        if self.autosave:
            self._load_from_file()

    def _load_from_file(self):
        # load the sales from a pickle file
        path = Configuration.sales_file
        if not os.path.exists(path):
            return
        with open(path, "rb") as f:
            self._sales = pickle.load(f)
        if self._sales:
            self._controller._next_sale_id = max(self._sales.keys()) + 1

    def _save_to_file(self):
        # save the sales to a pickle file
        path = Configuration.sales_file
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            pickle.dump(self._sales, f)

    def search_sale(self, key):
        # search sale by id
        return self._sales.get(key, None)

    def create_sale(self, sale):
        # add new sale
        self._sales[sale.id] = sale
        if self.autosave:
            self._save_to_file()
        return sale


    def list_sales(self):
        # return a list of all sales
        return list(self._sales.values())
