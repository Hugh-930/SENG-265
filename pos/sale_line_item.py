class SaleLineItem:
    def __init__(self, code: int, quantity: int, upc: str, price: float):
        self.code = code
        self.quantity = quantity
        self.upc = upc
        self.price = price  # unit price at time of sale

    def get_subtotal(self) -> float:
        return round(self.quantity * self.price, 2)

    def __eq__(self, other):
        if not isinstance(other, SaleLineItem):
            return False
        return (self.code == other.code and self.quantity == other.quantity
                and self.upc == other.upc and self.price == other.price)

    def __str__(self):
        subtotal = self.get_subtotal()
        return f"{self.code} {self.quantity} {self.upc} {self.price:.2f} {subtotal:.2f}"

    def __repr__(self):
        return self.__str__()
