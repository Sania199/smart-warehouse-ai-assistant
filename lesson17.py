import json

with open("products.json", "r") as file:
    products = json.load(file)

for product in products:
    if product["name"] == "Printer":
        products.remove(product)
        print("Printer removed successfully!")

with open("products.json", "w") as file:
    json.dump(products, file, indent=4)

print("Updated inventory:")

for product in products:
    print(product["name"], "-", product["quantity"])