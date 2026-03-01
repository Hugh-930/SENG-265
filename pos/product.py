class Product:
    def __init__(self, upc, name, price):
        self.upc = upc
        self.name = name
        self.price = price

    def __eq__(self, other):        
        # Compare each attribute
        return (self.upc == other.upc and 
                self.name == other.name and 
                self.price == other.price)