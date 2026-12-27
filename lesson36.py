from haystack import Document
from haystack.document_stores.in_memory import InMemoryDocumentStore
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever

document_store = InMemoryDocumentStore()

documents = [
    Document(content="Laptop stock is 70 units. Location is A01."),
    Document(content="Keyboard stock is 30 units. Location is B02."),
    Document(content="Mouse stock is 40 units. Location is C03.")
]

document_store.write_documents(documents)

retriever = InMemoryBM25Retriever(document_store=document_store)

search_word = input("Which product do you want to find? ")

results = retriever.run(query=search_word)

if results["documents"]:
    for document in results["documents"]:
        print("Found:", document.content)
else:
    print("No matching document found.")