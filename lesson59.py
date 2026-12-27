import json

from haystack import Document
from haystack.document_stores.in_memory import InMemoryDocumentStore
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever

from haystack_integrations.components.generators.ollama import OllamaChatGenerator
from haystack.dataclasses import ChatMessage


# Load warehouse inventory
with open("warehouse.json", "r") as file:
    products = json.load(file)


# Create Haystack documents
documents = []

for product in products:
    documents.append(
        Document(
            content=(
                f"{product['product']} stock is "
                f"{product['quantity']} units. "
                f"Location is {product['location']}."
            )
        )
    )


# Store documents
document_store = InMemoryDocumentStore()
document_store.write_documents(documents)


# Create retriever
retriever = InMemoryBM25Retriever(
    document_store=document_store,
    top_k=1
)


# Ask a question
question = input("Ask your warehouse AI assistant: ")

# Handle common plural words
search_question = question.lower()
search_question = search_question.replace("keyboards", "keyboard")
search_question = search_question.replace("laptops", "laptop")
search_question = search_question.replace("mice", "mouse")
search_question = search_question.replace("printers", "printer")
search_question = search_question.replace("monitors", "monitor")


# Retrieve warehouse information
results = retriever.run(query=search_question)


if results["documents"]:

    context = "\n".join(
        document.content for document in results["documents"]
    )

    # Connect to Llama 3
    generator = OllamaChatGenerator(
        model="llama3:latest",
        timeout=300
    )

    messages = [
        ChatMessage.from_system(
            "Answer using only the warehouse information provided. "
            "If the information does not contain the answer, say so."
        ),
        ChatMessage.from_user(
            f"Warehouse information:\n{context}\n\n"
            f"Question: {question}"
        )
    ]

    response = generator.run(messages=messages)

    print("\n--- WAREHOUSE AI ANSWER ---")
    print(response["replies"][0].text)

else:
    print("No matching warehouse information found.")