#Internal in-mem array

inventory_db = []

class InventoryItem:
    def __init__(self, item_id, barcode, price, stock, product_details=None):
        self.id = item_id
        self.barcode = barcode
        self.price = float(price)
        self.stock = int(stock)
        self.product_details = product_details if product_details else {}

    def to_dict(self):
        return {
            "id": self.id,
            "barcode": self.barcode,
            "price": self.price,
            "stock": self.stock,
            "product_details": self.product_details
        }
        