products = [
    {"name": "Laptop", "quantity": 70},
    {"name": "Keyboard", "quantity": 30},
    {"name": "Mouse", "quantity": 40}
]


def update_stock(product_name, received_quantity):

    for product in products:

        if product["name"].lower() == product_name.lower():

            product["quantity"] += received_quantity

            print("Stock updated successfully!")
            print("Product:", product["name"])
            print("New quantity:", product["quantity"])

            return

    print("Product not found!")


update_stock("Laptop", 20)