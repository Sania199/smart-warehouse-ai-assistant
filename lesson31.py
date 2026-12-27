from haystack import Document

document = Document(
    content="Laptop stock is 70 units. Warehouse location is A01."
)

print("Document content:", document.content)