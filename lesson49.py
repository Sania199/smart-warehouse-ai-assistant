from haystack import Document
from haystack.document_stores.in_memory import InMemoryDocumentStore

document_store = InMemoryDocumentStore()

documents = [
    Document(
        content="Laptop stock is 70 units. Location is A01.",
        meta={"product": "Laptop", "quantity": 70, "location": "A01"}
    ),
    Document(
        content="Keyboard stock is 30 units. Location is B02.",
        meta={"product": "Keyboard", "quantity": 30, "location": "B02"}
    ),
    Document(
        content="Mouse stock is 5 units. Location is C03.",
        meta={"product": "Mouse", "quantity": 5, "location": "C03"}
    ),
    Document(
        content="Printer stock is 3 units. Location is D04.",
        meta={"product": "Printer", "quantity": 3, "location": "D04"}
    )
]

document_store.write_documents(documents)

threshold = int(input("Enter low stock threshold: "))

print("\n--- LOW STOCK REPORT ---")

for document in document_store.filter_documents():
    if document.meta["quantity"] < threshold:
        print("Product:", document.meta["product"])
        print("Stock:", document.meta["quantity"], "units")
        print("Location:", document.meta["location"])
        print("Status: LOW STOCK")
        print("--------------------")