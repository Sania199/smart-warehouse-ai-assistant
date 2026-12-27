import json

with open("products.json", "r") as file:
    products = json.load(file)

new_product = {
    "name": "Keyboard",
    "quantity": 30,
    "location": "B02"
}

product_exists = False

for product in products:
    if product["name"] == new_product["name"]:
        product_exists = True

if product_exists:
    print("Product already exists!")
else:
    products.append(new_product)

    with open("products.json", "w") as file:
        json.dump(products, file, indent=4)

    print("New product added successfully!")