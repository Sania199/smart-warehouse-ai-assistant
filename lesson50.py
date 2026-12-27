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

total_products = document_store.count_documents()

total_stock = 0

for document in document_store.filter_documents():
    total_stock += document.meta["quantity"]

average_stock = total_stock / total_products

print("\n--- WAREHOUSE SUMMARY ---")
print("Total products:", total_products)
print("Total stock:", total_stock, "units")
print("Average stock:", average_stock, "units")