
import json

with open("warehouse.json", "r") as file:
    products = json.load(file)

print("--- CURRENT INVENTORY ---")

for product in products:
    print(product["product"], "-", product["quantity"])

# Update Laptop stock
for product in products:
    if product["product"] == "Laptop":
        product["quantity"] = 100

# Save updated inventory
with open("warehouse.json", "w") as file:
    json.dump(products, file, indent=4)

print("\nLaptop stock updated and saved!")

# Verify saved data
with open("warehouse.json", "r") as file:
    updated_products = json.load(file)

for product in updated_products:
    if product["product"] == "Laptop":
        print("Laptop stock:", product["quantity"])
