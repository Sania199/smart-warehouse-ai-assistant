products = [
    {"name": "Laptop", "quantity": 50},
    {"name": "Keyboard", "quantity": 30},
    {"name": "Mouse", "quantity": 100},
    {"name": "Printer", "quantity": 20}
]

for product in products:
    if product["quantity"] < 25:
        print("Low stock:", product["name"])