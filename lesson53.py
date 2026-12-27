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
    )
]

document_store.write_documents(documents)

print("--- ADD NEW WAREHOUSE PRODUCT ---")

product_name = input("Enter product name: ").strip()

existing_products = [
    document.meta["product"].lower()
    for document in document_store.filter_documents()
]

if product_name.lower() in existing_products:
    print("Product already exists! Cannot add duplicate.")

else:
    quantity = int(input("Enter quantity: "))
    location = input("Enter warehouse location: ").strip()

    new_document = Document(
        content=f"{product_name} stock is {quantity} units.",
        meta={
            "product": product_name,
            "quantity": quantity,
            "location": location
        }
    )

    document_store.write_documents([new_document])

    print("Product added successfully!")

print("\n--- ALL WAREHOUSE PRODUCTS ---")

for document in document_store.filter_documents():
    print("Product:", document.meta["product"])
    print("Quantity:", document.meta["quantity"])
    print("Location:", document.meta["location"])
    print("--------------------")