from models.product import Product

class InventoryService:
    def __init__(self):
        self._products={}

    def add_product(self,product_id,name,decsription,price,quantity):
        if product_id in self._products:
            raise ValueError(f"Product with ID {product_id} already exists.")
        product = Product(product_id,name,decsription,price,quantity)
        self._products[product_id] = product

    def remove_product(self,product_id):
        if product_id not in self._products:
            raise ValueError(f"Product with ID {product_id} does not exist.")
        del self._products[product_id]


    def update_product_quantity(self,product_id,new_quantity):
        if product_id not in self._products:
            raise ValueError(f"Product with ID {product_id} does not exist.")
        self._products[product_id].update_quantity(new_quantity)


    def get_all_products(self):
        return list(self._products.values())

    def get_product_by_id(self,product_id):
        if product_id not in self._products:
            raise ValueError(f"Product with product ID {product_id} does not exist")
        return self._products[product_id]


    def check_stock(self,product_id,quantity):
        if product_id not in self._products:
            raise ValueError(f"Product with ID {product_id} does not exist.")
        product = self._products[product_id]
        return product.quantity >= quantity



