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
        """US19: Format a single line item for the receipt."""
        desc = controller.get_product_description(item.upc)
        return (f"{desc} qty:{item.quantity} "
                f"unit:{item.price:.2f} total:{item.get_subtotal():.2f}")

    def print_all_sale_line_items(self, controller):
        """US20: Header + each line item formatted."""
        lines = ["---- Sale Line Items ----"]
        for item in self.get_sale_line_items():
            lines.append(self.print_sale_line_item(item, controller))
        return "\n".join(lines)

    def _build_receipt(self, controller):
        """US21: Full receipt string."""
        lines = [f"Sale ID: {self.id}"]
        lines.append(self.print_all_sale_line_items(controller))
        lines.append(f"Sale Total: {self.total:.2f}")
        lines.append(f"GST (5%): {self.gst:.2f}")
        lines.append(f"PST (7%): {self.pst:.2f}")
        lines.append(f"Customer Total: {self.customer_total:.2f}")
        return "\n".join(lines)

    def __eq__(self, other):
        if not isinstance(other, Sale):
            return False
        return self.id == other.id

    def __str__(self):
        return (f"Sale ID: {self.id} Date: {self.date} "
                f"Total: {self.total:.2f} Customer Total: {self.customer_total:.2f}")

    def __repr__(self):
        return f"Sale(id={self.id}, date={self.date}, total={self.total})"
