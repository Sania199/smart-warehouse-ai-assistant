from haystack import Document, Pipeline
from haystack.document_stores.in_memory import InMemoryDocumentStore
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever

document_store = InMemoryDocumentStore()

documents = [
    Document(content="Laptop stock is 70 units. Location is A01."),
    Document(content="Keyboard stock is 30 units. Location is B02."),
    Document(content="Mouse stock is 40 units. Location is C03.")
]

document_store.write_documents(documents)
retriever = InMemoryBM25Retriever(
    document_store=document_store,
    top_k=1
)

pipeline = Pipeline()

pipeline.add_component("retriever", retriever)

question = input("Ask about a warehouse product: ")

result = pipeline.run({
    "retriever": {
        "query": question
    }
})

for document in result["retriever"]["documents"]:
    print("Answer:", document.content)