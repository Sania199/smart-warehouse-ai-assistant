products = [
    {"name": "Laptop", "quantity": 50},
    {"name": "Keyboard", "quantity": 30},
    {"name": "Mouse", "quantity": 100},
    {"name": "Printer", "quantity": 20}
]

total_stock = 0

for product in products:
    total_stock = total_stock + product["quantity"]

print("Total warehouse stock:", total_stock)