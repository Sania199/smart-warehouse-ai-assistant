from haystack import Document
from haystack.document_stores.in_memory import InMemoryDocumentStore

document_store = InMemoryDocumentStore()

documents = [
    Document(
        content="Laptop stock is 70 units.",
        meta={"product": "Laptop", "location": "A01", "quantity": 70}
    ),
    Document(
        content="Keyboard stock is 30 units.",
        meta={"product": "Keyboard", "location": "B02", "quantity": 30}
    ),
    Document(
        content="Mouse stock is 40 units.",
        meta={"product": "Mouse", "location": "C03", "quantity": 40}
    )
]

document_store.write_documents(documents)

results = document_store.filter_documents(
    filters={
        "field": "meta.location",
        "operator": "==",
        "value": "A01"
    }
)

for document in results:
    print("Product:", document.meta["product"])
    print("Location:", document.meta["location"])
    print("Quantity:", document.meta["quantity"])