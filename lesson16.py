import json

with open("products.json", "r") as file:
    products = json.load(file)

for product in products:
    if product["name"] == "Laptop":
        product["quantity"] = product["quantity"] + 20
        print("Laptop stock updated!")

with open("products.json", "w") as file:
    json.dump(products, file, indent=4)

for product in products:
    print(product["name"], "-", product["quantity"])