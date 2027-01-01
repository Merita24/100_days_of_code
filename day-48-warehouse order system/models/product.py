class Product:
    def __init__(self,product_id,name,description,price,quantity):
        self._product_id = product_id
        self._name = name
        self._description = description
        self._price = price
        self._quantity = quantity



    @property
    def product_id(self):
        return self._product_id

    @property 
    def name(self):
        return self.name

    @property
    def description(self):
        return self._description

    @property
    def price(self):
        return self._price


    @property
    def quantity(self):
        return self._quantity

    def __str__(self):
        return f"Product ID: {self._product_id}, Name: {self._name}, Description: {self._description}, Price: {self._price}, Quantity: {self._quantity}"


    def update_quantity(self, new_quantity):
        self._quantity = new_quantity