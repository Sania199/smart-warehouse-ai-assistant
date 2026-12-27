
import json

def load_products():
    with open("products.json", "r") as file:
        return json.load(file)


def show_products(products):
    for product in products:
        print(
            product["name"],
            "- Quantity:",
            product["quantity"],
            "- Location:",
            product["location"]
        )


products = load_products()

while True:
    print("\n--- WAREHOUSE INVENTORY ---")
    print("1. View products")
    print("2. Add product")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_products(products)

    elif choice == "2":
        name = input("Product name: ")

        product_exists = False

        for product in products:
            if product["name"].lower() == name.lower():
                product_exists = True

        if product_exists:
            print("Product already exists!")
        else:
            try:
                quantity = int(input("Quantity: "))
            except ValueError:
                print("Please enter numbers only!")
                continue

            if quantity <= 0:
                print("Quantity must be greater than zero!")
                continue

            location = input("Warehouse location: ")

            products.append({
                "name": name,
                "quantity": quantity,
                "location": location
            })

            with open("products.json", "w") as file:
                json.dump(products, file, indent=4)

            print("Product added successfully!")
            if quantity <= 0:
                print("Quantity must be greater than zero!")
                continue

            location = input("Warehouse location: ")

            products.append({
                "name": name,
                "quantity": quantity,
                "location": location
            })

            with open("products.json", "w") as file:
                json.dump(products, file, indent=4)

            print("Product added successfully!")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option!")
