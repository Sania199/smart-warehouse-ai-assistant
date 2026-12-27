from haystack import Document
from haystack.document_stores.in_memory import InMemoryDocumentStore
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever
from haystack_integrations.components.generators.ollama import OllamaChatGenerator
from haystack.dataclasses import ChatMessage

# 1. Create warehouse documents
document_store = InMemoryDocumentStore()

documents = [
    Document(content="Laptop stock is 70 units. Location is A01."),
    Document(content="Keyboard stock is 30 units. Location is B02."),
    Document(content="Mouse stock is 40 units. Location is C03.")
]

document_store.write_documents(documents)

# 2. Create the retriever
retriever = InMemoryBM25Retriever(
    document_store=document_store,
    top_k=1
)

# 3. Ask the user
question = input("Ask your warehouse assistant: ")

# 4. Retrieve relevant information
search_question = question.lower()

if "keyboards" in search_question:
    search_question = search_question.replace("keyboards", "keyboard")

if "laptops" in search_question:
    search_question = search_question.replace("laptops", "laptop")

if "mice" in search_question:
    search_question = search_question.replace("mice", "mouse")

results = retriever.run(query=search_question)
if results["documents"]:
    context = "\n".join(
        document.content for document in results["documents"]
    )

    # 5. Send the information to Llama 3
    generator = OllamaChatGenerator(model="llama3:latest")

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