import json

with open("products.json", "r") as file:
    products = json.load(file)

for product in products:
    print("Product:", product["name"])
    print("Quantity:", product["quantity"])
    print("Location:", product["location"])
    print("--------------------")