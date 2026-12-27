from dataclasses import replace

from haystack import Document
from haystack.document_stores.in_memory import InMemoryDocumentStore

document_store = InMemoryDocumentStore()

documents = [
    Document(
        content="Laptop stock is 70 units.",
        meta={"product": "Laptop", "quantity": 70, "location": "A01"}
    ),
    Document(
        content="Keyboard stock is 30 units.",
        meta={"product": "Keyboard", "quantity": 30, "location": "B02"}
    ),
    Document(
        content="Mouse stock is 40 units.",
        meta={"product": "Mouse", "quantity": 40, "location": "C03"}
    )
]

document_store.write_documents(documents)

print("--- UPDATE WAREHOUSE STOCK ---")

product_name = input("Enter product name: ").strip().lower()
new_quantity = int(input("Enter new stock quantity: "))

found = False

for document in document_store.filter_documents():
    if document.meta["product"].lower() == product_name:

        updated_document = replace(
            document,
            content=f"{document.meta['product']} stock is {new_quantity} units.",
            meta={**document.meta, "quantity": new_quantity}
        )

        document_store.delete_documents([document.id])
        document_store.write_documents([updated_document])

        found = True
        print("\nStock updated successfully!")
        break

if not found:
    print("\nProduct not found!")

print("\n--- UPDATED WAREHOUSE INVENTORY ---")

for document in document_store.filter_documents():
    print("Product:", document.meta["product"])
    print("Quantity:", document.meta["quantity"])
    print("Location:", document.meta["location"])
    print("--------------------")