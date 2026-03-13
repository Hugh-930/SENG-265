from datetime import date


class Sale:
    def __init__(self, id=None, date_value=None, total=None,
                 gst=None, pst=None, customer_total=None, sale_receipt=None):
        # Fields set either by constructor (tests) or by finish()
        self.id = id
        self.date = date_value
        self.total = total
        self.gst = gst
        self.pst = pst
        self.customer_total = customer_total
        self.sale_receipt = sale_receipt

        # Internal: line items and auto-increment counter
        self._sale_line_items = {}   # code -> SaleLineItem
        self._next_item_code = 1
        
    def search_sale_line_item(self, code):
        """US15: Search for a line item by its code."""
        return self._sale_line_items.get(code)

    def create_sale_line_item(self, quantity,price, upc):
        # US16: pure creation, no adding
        from pos.sale_line_item import SaleLineItem
        item = SaleLineItem(self._next_item_code, quantity, price, upc)
        self._sale_line_items[item.code] = item
        self._next_item_code += 1
        return item

    def add_sale_line_item(self, item):
        # US17: adding it to the sale
        self._sale_line_items[item.code] = item
    
    def get_number_sale_line_items(self):
        """Helper for tests to check number of line items in the current sale."""
        return len(self.get_sale_line_items())
    

    def get_sale_line_items(self):
        """Return line items in insertion order (by code)."""
        return [self._sale_line_items[k] for k in sorted(self._sale_line_items)]

    def finish(self, sale_id, controller):
        """US18: Finalize sale — compute totals, generate receipt, store everything."""
        self.id = sale_id
        self.date = date.today()
        subtotal = sum(item.get_subtotal() for item in self.get_sale_line_items())
        self.total = round(subtotal, 2)
        self.gst = round(subtotal * 0.05, 2)
        self.pst = round(subtotal * 0.07, 2)
        self.customer_total = round(self.total + self.gst + self.pst, 2)
        # US21: build and store the receipt string
        self.sale_receipt = self._build_receipt(controller)

    def print_sale_line_item(self, item, controller):
        desc = controller.get_product_description(item.upc)
        qty = item.quantity
        unit = item.price
        subtotal = item.get_subtotal()
        return f"{desc:31}- {qty:>6.2f} x {unit:>6.2f} - {subtotal:>6.2f}\n"

    def print_all_sale_line_items(self, controller):
        result = ""
        for item in self.get_sale_line_items():
            result += self.print_sale_line_item(item, controller)
        return result

    def _build_receipt(self, controller):
        sep = "-----------------------------------------------------------\n"
        receipt = "MARKET AT VICTORIA - SALES RECEIPT\n\n"
        receipt += f"Sale # {self.id}\n\n"
        receipt += sep
        receipt += "ITEM NAME                      -    QTY x   UNIT - SUBTOTAL\n\n"
        receipt += self.print_all_sale_line_items(controller)
        receipt += sep
        receipt += f"{('NET SALE'): <49}- {self.total:6.2f}\n"
        receipt += f"{('GST (5%)'): <49}- {self.gst:6.2f}\n"
        receipt += f"{('PST (7%)'): <49}- {self.pst:6.2f}\n"
        receipt += sep
        receipt += f"{('TOTAL SALE'): <49}- {self.customer_total:6.2f}\n"
        return receipt

    def get_sale_receipt(self):
        return self.sale_receipt

    def __eq__(self, other):
        if not isinstance(other, Sale):
            return False
        return self.id == other.id

    def __str__(self):
        return (f"Sale ID: {self.id} Date: {self.date} "
                f"Total: {self.total:.2f} Customer Total: {self.customer_total:.2f}")

    def __repr__(self):
        return f"Sale(id={self.id}, date={self.date}, total={self.total})"
