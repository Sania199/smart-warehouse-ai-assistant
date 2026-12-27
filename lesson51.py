from haystack import Document
from haystack.document_stores.in_memory import InMemoryDocumentStore

document_store = InMemoryDocumentStore()

documents = [
    Document(content="Laptop stock is 70 units.", meta={"product": "Laptop", "quantity": 70}),
    Document(content="Keyboard stock is 30 units.", meta={"product": "Keyboard", "quantity": 30}),
    Document(content="Mouse stock is 5 units.", meta={"product": "Mouse", "quantity": 5}),
    Document(content="Printer stock is 3 units.", meta={"product": "Printer", "quantity": 3})
]

document_store.write_documents(documents)

print("\n--- WAREHOUSE REPORT MENU ---")
print("1. Total inventory summary")
print("2. Low stock report")
print("3. Show all products")

choice = input("\nChoose a report (1, 2, or 3): ")

if choice == "1":
    total_stock = 0

    for document in document_store.filter_documents():
        total_stock += document.meta["quantity"]

    print("\nTotal products:", document_store.count_documents())
    print("Total stock:", total_stock, "units")

elif choice == "2":
    print("\n--- LOW STOCK REPORT ---")

    for document in document_store.filter_documents():
        if document.meta["quantity"] < 10:
            print(document.meta["product"], "-", document.meta["quantity"], "units")

elif choice == "3":
    print("\n--- ALL WAREHOUSE PRODUCTS ---")

    for document in document_store.filter_documents():
        print(
            document.meta["product"],
            "-",
            document.meta["quantity"],
            "units"
        )

else:
    print("Invalid choice. Please select 1, 2, or 3.")