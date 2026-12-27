
import json

from haystack import Document
from haystack.document_stores.in_memory import InMemoryDocumentStore
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever

from haystack_integrations.components.generators.ollama import OllamaChatGenerator
from haystack.dataclasses import ChatMessage


# LOAD INVENTORY

def load_inventory():
    with open("warehouse.json", "r") as file:
        return json.load(file)


# SAVE INVENTORY

def save_inventory(products):
    with open("warehouse.json", "w") as file:
        json.dump(products, file, indent=4)


# CREATE HAYSTACK DOCUMENT STORE

def create_document_store(products):
    store = InMemoryDocumentStore()

    documents = []

    for product in products:
        documents.append(
            Document(
                content=(
                    f"{product['product']} stock is "
                    f"{product['quantity']} units. "
                    f"Location is {product['location']}."
                ),
                meta=product
            )
        )

    store.write_documents(documents)
    return store


# VIEW ALL PRODUCTS

def view_products(products):
    print("\n--- WAREHOUSE INVENTORY ---")

    for product in products:
        print("\nProduct:", product["product"])
        print("Stock:", product["quantity"], "units")
        print("Location:", product["location"])
        print("--------------------")


# ADD A PRODUCT

def add_product(products):
    name = input("Enter product name: ").strip()

    if not name:
        print("Product name cannot be empty!")
        return

    for product in products:
        if product["product"].lower() == name.lower():
            print("Product already exists!")
            return

    try:
        quantity = int(input("Enter stock quantity: "))

        if quantity < 0:
            print("Quantity cannot be negative!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    location = input("Enter warehouse location: ").strip()

    if not location:
        print("Location cannot be empty!")
        return

    products.append({
        "product": name,
        "quantity": quantity,
        "location": location
    })

    save_inventory(products)
    print("Product added successfully!")


# UPDATE PRODUCT STOCK

def update_stock(products):
    name = input("Enter product name to update: ").strip()

    for product in products:
        if product["product"].lower() == name.lower():

            try:
                new_quantity = int(input("Enter new stock quantity: "))

                if new_quantity < 0:
                    print("Quantity cannot be negative!")
                    return

            except ValueError:
                print("Please enter a valid number!")
                return

            product["quantity"] = new_quantity

            save_inventory(products)
            print("Stock updated successfully!")
            return

    print("Product not found!")


# REMOVE A PRODUCT

def remove_product(products):
    name = input("Enter product name to remove: ").strip()

    for product in products:
        if product["product"].lower() == name.lower():

            products.remove(product)
            save_inventory(products)

            print("Product removed successfully!")
            return

    print("Product not found!")


# SEARCH FOR A PRODUCT

def search_product(products):
    name = input("Enter product name to search: ").strip()

    for product in products:
        if product["product"].lower() == name.lower():

            print("\nProduct:", product["product"])
            print("Stock:", product["quantity"], "units")
            print("Location:", product["location"])
            return

    print("Product not found!")


# LOW STOCK REPORT

def low_stock_report(products):
    try:
        threshold = int(input("Enter low stock threshold: "))

        if threshold < 0:
            print("Threshold cannot be negative!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    print("\n--- LOW STOCK REPORT ---")

    found = False

    for product in products:
        if product["quantity"] < threshold:

            found = True

            print("\nProduct:", product["product"])
            print("Stock:", product["quantity"], "units")
            print("Location:", product["location"])
            print("Status: LOW STOCK")
            print("--------------------")

    if not found:
        print("No products below the threshold!")


# ASK WAREHOUSE AI

def ask_warehouse_ai(products):

    if not products:
        print("No warehouse products available!")
        return

    documents = []

    for product in products:
        documents.append(
            Document(
                content=(
                    f"{product['product']} stock is "
                    f"{product['quantity']} units. "
                    f"Location is {product['location']}."
                )
            )
        )

    document_store = InMemoryDocumentStore()
    document_store.write_documents(documents)

    retriever = InMemoryBM25Retriever(
        document_store=document_store,
        top_k=1
    )

    question = input("Ask your warehouse AI assistant: ")

    search_question = question.lower()

    search_question = search_question.replace("keyboards", "keyboard")
    search_question = search_question.replace("laptops", "laptop")
    search_question = search_question.replace("mice", "mouse")
    search_question = search_question.replace("printers", "printer")
    search_question = search_question.replace("monitors", "monitor")

    results = retriever.run(query=search_question)

    if results["documents"]:

        context = "\n".join(
            document.content
            for document in results["documents"]
        )

        generator = OllamaChatGenerator(
            model="llama3:latest",
            timeout=300
        )

        messages = [
            ChatMessage.from_system(
                "Answer using only the warehouse information provided. "
                "If the information does not contain the answer, say so."
            ),
            ChatMessage.from_user(
                f"Warehouse information:\n{context}\n\n"
                f"Question: {question}"
            )
        ]

        response = generator.run(messages=messages)

        print("\n--- WAREHOUSE AI ANSWER ---")
        print(response["replies"][0].text)

    else:
        print("No matching warehouse information found!")


# MAIN PROGRAM

products = load_inventory()
document_store = create_document_store(products)

while True:

    print("\n================================")
    print("     SMART WAREHOUSE ASSISTANT")
    print("================================")

    print("\n1. View all products")
    print("2. Exit")
    print("3. Add a product")
    print("4. Update product stock")
    print("5. Remove a product")
    print("6. Search for a product")
    print("7. Low stock report")
    print("8. Ask Warehouse AI")

    choice = input("\nChoose an option: ").strip()

    if choice == "1":
        view_products(products)

    elif choice == "2":
        print("Thank you for using Warehouse Assistant!")
        break

    elif choice == "3":
        add_product(products)
        document_store = create_document_store(products)

    elif choice == "4":
        update_stock(products)
        document_store = create_document_store(products)

    elif choice == "5":
        remove_product(products)
        document_store = create_document_store(products)

    elif choice == "6":
        search_product(products)

    elif choice == "7":
        low_stock_report(products)

    elif choice == "8":
        ask_warehouse_ai(products)

    else:
        print("Invalid choice! Please select 1 to 8.")
