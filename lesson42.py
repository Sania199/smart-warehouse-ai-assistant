
from haystack import Document
from haystack.document_stores.in_memory import InMemoryDocumentStore

# Create document store
document_store = InMemoryDocumentStore()

# Create warehouse documents
documents = [
    Document(
        content="Laptop stock is 70 units.",
        meta={"product": "laptop", "location": "A01", "quantity": 70}
    ),
    Document(
        content="Keyboard stock is 30 units.",
        meta={"product": "keyboard", "location": "B02", "quantity": 30}
    ),
    Document(
        content="Mouse stock is 40 units.",
        meta={"product": "mouse", "location": "C03", "quantity": 40}
    )
]

# Save documents
document_store.write_documents(documents)

# Ask user for product
product_name = input("Enter product name: ").strip().lower()

# Search product
results = document_store.filter_documents(
    filters={
        "field": "meta.product",
        "operator": "==",
        "value": product_name
    }
)

# Display results
if results:
    for document in results:
        print("\nProduct:", document.meta["product"].title())
        print("Location:", document.meta["location"])
        print("Quantity:", document.meta["quantity"])
else:
    print("Product not found!")
