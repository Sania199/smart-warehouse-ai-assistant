
products = [
    {"name": "Laptop", "quantity": 50, "location": "A01"},
    {"name": "Keyboard", "quantity": 30, "location": "B02"},
    {"name": "Mouse", "quantity": 100, "location": "C03"},
    {"name": "Printer", "quantity": 20, "location": "D04"}
]

for product in products:
    print("Product:", product["name"])
    print("Quantity:", product["quantity"])
    print("Location:", product["location"])
    print("--------------------")
