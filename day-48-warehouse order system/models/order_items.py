from models.orders import Orders
from models.product import Product

class order_items:
    def __init__(self,product_id,quantity):

        self._product_id = product_id
        self._quantity = quantity

   
    @property
    def product_id(self):
        return self._product_id

    @property
    def quantity(self):
        return self._quantity


    def __str__(self):
        return f"Product ID: {self._product_id}, Quantity: {self._quantity}"