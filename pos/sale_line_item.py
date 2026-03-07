class SaleLineItem:
    def __init__(self, code, quantity, price, upc ):
        self.code = code
        self.quantity = quantity
        self.upc = upc
        self.price = float(price)  # unit price captured at time of sale

    def get_subtotal(self):
        """Returns quantity * unit price, rounded to 2 decimal places."""
        return round(self.quantity * self.price, 2)

    def __eq__(self, other):
        if not isinstance(other, SaleLineItem):
            return False
        return (self.code == other.code and self.quantity == other.quantity
                and self.upc == other.upc and self.price == other.price)

    def __str__(self):
        return (f"{self.code} upc:{self.upc} qty:{self.quantity} "
                f"unit:{self.price:.2f} subtotal:{self.get_subtotal():.2f}")

    def __repr__(self):
        return (f"SaleLineItem({self.code}, {self.quantity}, "
                f"'{self.upc}', {self.price})")
