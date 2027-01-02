from models.order_items import Order_items
from models.orders import Orders


class OrderService:
    def __init__(self, inventory_service):
        self.inventory_service = inventory_service
        self.orders={}

    def create_order(self, order_id, items):
        order= Orders(order_id, customer_id=None)
        self.orders[order_id]=order
        return order

    
    def add_item_to_order(self, order_id, product_id, quantity):

        order = self.get_order_by_id(order_id)

        if order.status != "Pending":
            raise ValueError("Cannot modify a non-pending order.")

        product = self._inventory_service.get_product_by_id(product_id)

        if not self._inventory_service.check_stock(product_id, quantity):
            raise ValueError("Insufficient stock.")

        product.update_stock(-quantity)

        order_item = Order_items(product, quantity)

        order.add_item(order_item)

        return order_item

    def get_order_by_id(self, order_id):

        if order_id not in self._orders:
            raise ValueError("Order not found.")

        return self._orders[order_id]

    def get_all_orders(self):
        return list(self._orders.values())


    