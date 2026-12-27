from haystack import Document

document = Document(
    content="Laptop stock is 70 units.",
    meta={
        "product": "Laptop",
        "location": "A01",
        "quantity": 70
    }
)

print("Content:", document.content)
print("Product:", document.meta["product"])
print("Location:", document.meta["location"])
print("Quantity:", document.meta["quantity"])