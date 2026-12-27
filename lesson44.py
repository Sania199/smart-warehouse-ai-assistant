from haystack import Document
from haystack.document_stores.in_memory import InMemoryDocumentStore

document_store = InMemoryDocumentStore()

documents = [
    Document(
        content="Laptop stock is 70 units. Location is A01.",
        meta={"product": "laptop", "location": "A01", "quantity": 70}
    ),
    Document(
        content="Keyboard stock is 30 units. Location is B02.",
        meta={"product": "keyboard", "location": "B02", "quantity": 30}
    ),
    Document(
        content="Mouse stock is 40 units. Location is C03.",
        meta={"product": "mouse", "location": "C03", "quantity": 40}
    )
]

document_store.write_documents(documents)

print("--- WAREHOUSE AI ASSISTANT ---")

question = input("Ask a question: ").strip().lower()

found = False

for document in document_store.filter_documents():
    product = document.meta["product"]

    if product in question:
        print("\nProduct:", product.title())
        print("Stock:", document.meta["quantity"], "units")
        print("Location:", document.meta["location"])
        found = True
        break

if not found:
    print("Sorry, I could not find that product.")