import json
from pathlib import Path


class WarehouseRepository:

    def __init__(self, file_path="data/warehouse.json"):
        self._file_path = Path(file_path)
        self._file_path.parent.mkdir(parents=True, exist_ok=True)

        if not self._file_path.exists():
            self._save_data({"products": [], "orders": []})

    def save(self, inventory_service, order_service):

        data = {
            "products": [],
            "orders": []
        }

        # Save products
        for product in inventory_service.get_all_products():

            data["products"].append({
                "product_id": product.product_id,
                "name": product.name,
                "price": product.price,
                "quantity": product.quantity
            })

        # Save orders
        for order in order_service.get_all_orders():

            order_data = {
                "order_id": order.order_id,
                "customer_name": order.customer_name,
                "status": order.status,
                "created_at": order.created_at.isoformat(),
                "items": []
            }

            for item in order.items:

                order_data["items"].append({
                    "product_id": item.product.product_id,
                    "quantity": item.quantity
                })

            data["orders"].append(order_data)

        self._save_data(data)

    def _save_data(self, data):

        with open(self._file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load(self):

        with open(self._file_path, "r", encoding="utf-8") as file:
            return json.load(file)