class Product:
    def __init__(self, upc, description, price):
        self.upc = upc
        self.description = description
        self.price = price

    def __eq__(self, other):        
        # Compare each attribute
        return (self.upc == other.upc and 
                self.description == other.description and 
                self.price == other.price)
    
    def __str__(self):
        # Format: UPC, Description, and Price with 2 decimal places
        return f"{self.upc} {self.description} {self.price:.2f}"

    def __repr__(self):
        return f"Product('{self.upc}', '{self.description}', {self.price})"