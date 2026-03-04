class Sale:
    def __init__(self, id, date, total, gst, pst, customer_total, sale_receipt):
        self.id = id
        self.date = date
        self.total = total
        self.gst = gst
        self.pst = pst
        self.customer_total = customer_total
        self.sale_receipt = sale_receipt