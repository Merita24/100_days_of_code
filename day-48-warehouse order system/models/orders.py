from models.product import Product

class Orders:
    def __init__(self,order_id,customer_id):
        self._order_id = order_id
        self._customer_id = customer_id
        self.items=[]
    



    @property
    def order_id(self):
        return self._order_id


    @property
    def customer_id(self):
        return self._customer_id

    def add_item(self, item):
        self.items.append(item)


    def remove_item(self, item):
        self.items.remove(item)

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item.quantity * item.product.price

        return total

    def __str__(self):
        items_str = ', '.join(str(item) for item in self.items)
        return f"Order ID: {self._order_id}, Customer ID: {self._customer_id}, Items: [{items_str}]"



    
