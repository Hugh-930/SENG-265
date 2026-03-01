class Product:
    def __init__(self, upc, description, current_price):
        self.upc = upc
        self.description = description
        self.current_price = current_price

    def __eq__(self, other):        
        # Compare each attribute
        return (self.upc == other.upc and 
                self.description == other.description and 
                self.current_price == other.current_price)
    
    def __str__(self):
        # Format: UPC, Description, and Price with 2 decimal places
        return f"{self.upc} {self.description} {self.current_price:.2f}"

    def __repr__(self):
        return f"Product('{self.upc}', '{self.description}', {self.current_price})"