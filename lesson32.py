from haystack import Document

documents = [
    Document(content="Laptop stock is 70 units. Location is A01."),
    Document(content="Keyboard stock is 30 units. Location is B02."),
    Document(content="Mouse stock is 40 units. Location is C03.")
]

for document in documents:
    print(document.content)
    print("-------------------")