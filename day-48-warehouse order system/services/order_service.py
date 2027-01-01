from models.order_items import order_items
from models.orders import Orders


class OrderService:
    def __init__(self, inventory_service):
        self.inventory_service = inventory_service
        self.orders={}

    def create_order(self, order_id, items):
        order= Orders(order_id, customer_id=None)
        self.orders[order_id]=order
        return order

    
