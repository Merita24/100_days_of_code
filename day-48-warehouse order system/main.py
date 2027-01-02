from services.inventory_service import InventoryService
from services.order_service import OrderService
from repository.warehouse_repository import WarehouseRepository


# Initialize services
inventory = InventoryService()
orders = OrderService(inventory)
repository = WarehouseRepository()


def display_menu():
    print("\n====== WAREHOUSE MANAGEMENT SYSTEM ======")
    print("1. Add Product")
    print("2. View Inventory")
    print("3. Update Stock")
    print("4. Create Order")
    print("5. Add Item to Order")
    print("6. View Orders")
    print("7. Fulfil Order")
    print("8. Cancel Order")
    print("9. Save Warehouse Data")
    print("10. Exit")


def add_product():
    try:
        name = input("Product name: ")
        price = float(input("Product price: "))
        quantity = int(input("Initial stock quantity: "))

        product = inventory.add_product(name, price, quantity)

        print("\nProduct added successfully!")
        print(product)

    except ValueError as error:
        print("Error:", error)


def view_inventory():
    products = inventory.get_all_products()

    if not products:
        print("\nNo products found.")
        return

    print("\n====== WAREHOUSE INVENTORY ======")

    for product in products:
        print(product)


def update_stock():
    try:
        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter quantity to add/remove: "))

        product = inventory.update_stock(product_id, quantity)

        print("\nStock updated successfully!")
        print(product)

    except ValueError as error:
        print("Error:", error)


def create_order():
    try:
        customer_name = input("Enter customer name: ")

        order = orders.create_order(customer_name)

        print("\nOrder created successfully!")
        print(order)

    except ValueError as error:
        print("Error:", error)


def add_item_to_order():
    try:
        order_id = int(input("Enter order ID: "))
        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter quantity: "))

        item = orders.add_item(order_id, product_id, quantity)

        print("\nItem added to order successfully!")
        print(item)

    except ValueError as error:
        print("Error:", error)


def view_orders():
    all_orders = orders.get_all_orders()

    if not all_orders:
        print("\nNo orders found.")
        return

    print("\n====== CUSTOMER ORDERS ======")

    for order in all_orders:
        print(order)

        for item in order.items:
            print("  ", item)


def fulfil_order():
    try:
        order_id = int(input("Enter order ID: "))

        order = orders.fulfil_order(order_id)

        print("\nOrder fulfilled successfully!")
        print(order)

    except ValueError as error:
        print("Error:", error)


def cancel_order():
    try:
        order_id = int(input("Enter order ID: "))

        order = orders.cancel_order(order_id)

        print("\nOrder cancelled successfully!")
        print(order)

    except ValueError as error:
        print("Error:", error)


def save_data():
    repository.save(inventory, orders)
    print("\nWarehouse data saved successfully!")


# Main application loop
while True:

    display_menu()

    choice = input("\nChoose an option: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        view_inventory()

    elif choice == "3":
        update_stock()

    elif choice == "4":
        create_order()

    elif choice == "5":
        add_item_to_order()

    elif choice == "6":
        view_orders()

    elif choice == "7":
        fulfil_order()

    elif choice == "8":
        cancel_order()

    elif choice == "9":
        save_data()

    elif choice == "10":
        print("\nThank you for using the Warehouse Management System!")
        break

    else:
        print("\nInvalid option. Please try again.")