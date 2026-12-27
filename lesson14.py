import json

with open("products.json", "r") as file:
    products = json.load(file)

new_product = {
    "name": "Keyboard",
    "quantity": 30,
    "location": "B02"
}

products.append(new_product)

with open("products.json", "w") as file:
    json.dump(products, file, indent=4)

print("New product added successfully!")

for product in products:
    print(product["name"], "-", product["quantity"])