
# Smart Warehouse AI Assistant
### Building an AI-powered warehouse application with Python, Haystack and Llama 3
import: https://raw.githubusercontent.com/LiaTemplates/mermaid_template/0.1.4/README.md
**Author:** Sania
**GitHub Repository:**  
[Smart Warehouse AI Assistant](https://github.com/Sania199/smart-warehouse-ai-assistant)

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Haystack](https://img.shields.io/badge/Haystack-3-orange)
![AI](https://img.shields.io/badge/AI-Llama%203-green)

---

# 1. Introduction

## Project Background

Warehouse management involves maintaining product information, monitoring stock levels, tracking storage locations and responding to inventory questions.

This project demonstrates how Python and Artificial Intelligence can support these activities.

The Smart Warehouse AI Assistant combines traditional inventory management with an AI-powered question-answering feature.

### Project objectives

- Build a warehouse inventory management application.
- Store inventory data using JSON.
- Implement product search and stock updates.
- Generate low-stock reports.
- Retrieve relevant warehouse information using Haystack.
- Generate answers using Llama 3.

### Project repository

[Explore the source code on GitHub](https://github.com/Sania199/smart-warehouse-ai-assistant)

---

# 2. Technologies and Tools

| Technology | Application |
|---|---|
| Python | Application development |
| Haystack | Document retrieval |
| BM25 | Information retrieval |
| Ollama | Local model execution |
| Llama 3 | AI answer generation |
| JSON | Inventory storage |
| Git | Version control |
| GitHub | Source code hosting |

## Knowledge Check

Which programming language was used to develop this project?

- [( )] Java
- [(X)] Python
- [( )] C++
- [( )] JavaScript

---

## Project Architecture

The following diagram illustrates the workflow of the Smart Warehouse AI Assistant.



    flowchart TD
        A["User"] --> B["Python Warehouse Assistant"]
        B --> C["Warehouse Inventory: warehouse.json"]
        C --> D["Haystack Documents"]
        D --> E["InMemoryDocumentStore"]
        E --> F["BM25 Retriever"]
        F --> G["Relevant Warehouse Information"]
        G --> H["Ollama + Llama 3"]
        H --> I["AI Generated Answer"]
        I --> A
        B --> J["Inventory Management"]
        J --> C



The `.venv` folder is excluded from GitHub using `.gitignore`.

### Main application files

**warehouse_ai.py**

Contains the main warehouse management application and AI functionality.

**warehouse.json**

Stores the warehouse inventory.

**README.md**

Explains the project and installation instructions.

**lesson files**

Contain practical Python and Haystack exercises completed during development.

---

# 4. Warehouse Inventory Management

The application provides the following features:

1. View all products.
2. Exit the application.
3. Add a product.
4. Update product stock.
5. Remove a product.
6. Search for a product.
7. Generate a low-stock report.
8. Ask Warehouse AI.

## Example inventory

```json
[
    {
        "product": "Laptop",
        "quantity": 100,
        "location": "A01"
    },
    {
        "product": "Keyboard",
        "quantity": 50,
        "location": "B02"
    },
    {
        "product": "Mouse",
        "quantity": 40,
        "location": "C03"
    },
    {
        "product": "Monitor",
        "quantity": 25,
        "location": "E01"
    }
]
```

## Practical Exercise

If a warehouse has 50 keyboards and receives 20 additional keyboards, what is the new stock?

[[70]]

---

# 5. JSON Data Persistence

JSON is used to store warehouse information permanently.

Python loads the inventory using `json.load()` and saves updates using `json.dump()`.

### Example

```python
import json

with open("warehouse.json", "r") as file:
    products = json.load(file)

print(products)
```

### Saving inventory

```python
with open("warehouse.json", "w") as file:
    json.dump(products, file, indent=4)
```

**Learning outcome:** Understand how Python applications read and update structured data.

---

# 6. Introduction to Haystack

Haystack is an open-source framework for building applications involving information retrieval and language models.

In this project, Haystack is used to represent warehouse inventory as documents.

### Creating a document

```python
from haystack import Document

document = Document(
    content="Keyboard stock is 50 units. Location is B02."
)

print(document.content)
```

A document contains information that can be stored and retrieved.

## Document Store

The project uses `InMemoryDocumentStore` to store documents during application execution.

```python
from haystack.document_stores.in_memory import InMemoryDocumentStore

document_store = InMemoryDocumentStore()

document_store.write_documents([document])

print(document_store.count_documents())
```

---

# 7. Information Retrieval with BM25

BM25 is a ranking algorithm used in information retrieval.

It helps find documents relevant to a user's search query.

### Retriever example

```python
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever

retriever = InMemoryBM25Retriever(
    document_store=document_store,
    top_k=1
)
```

The `top_k=1` setting requests one top-ranked document.

### Example query

```python
results = retriever.run(
    query="keyboard"
)

for document in results["documents"]:
    print(document.content)
```

### Knowledge Check

What is the main purpose of BM25?

- [( )] Store inventory permanently
- [(X)] Retrieve relevant documents
- [( )] Generate images
- [( )] Install Python packages

---

# 8. Local AI with Ollama and Llama 3

Ollama allows language models to run locally.

This project uses the Llama 3 model to generate natural-language answers.

### Model configuration

```python
from haystack_integrations.components.generators.ollama import (
    OllamaChatGenerator
)

generator = OllamaChatGenerator(
    model="llama3:latest",
    timeout=300
)
```

### User message

```python
from haystack.dataclasses import ChatMessage

messages = [
    ChatMessage.from_user(
        "What is SAP EWM?"
    )
]

response = generator.run(
    messages=messages
)

print(response["replies"][0].text)
```

The model receives a question and generates a response.

---

# 9. Retrieval-Augmented Generation (RAG)

## What is RAG?

Retrieval-Augmented Generation combines information retrieval with language generation.

Instead of asking the language model to answer only from its general training, the application first retrieves relevant warehouse information.

### Architecture

```text
       User Question
             |
             v
       Haystack Retriever
             |
             v
      Relevant Documents
             |
             v
         Context
             |
             v
          Llama 3
             |
             v
       AI Generated Answer
```

### RAG process in this project

1. Load inventory from JSON.
2. Convert products into Haystack documents.
3. Store the documents.
4. Retrieve relevant information using BM25.
5. Send the retrieved information and user question to Llama 3.
6. Display the generated answer.

### Example question

**User:** How many keyboards are in stock?

**Retrieved information:**

Keyboard stock is 50 units. Location is B02.

**AI response:**

According to the warehouse information, there are 50 units of keyboards in stock.

## Knowledge Check

What does RAG stand for?

- [( )] Random Answer Generation
- [(X)] Retrieval-Augmented Generation
- [( )] Real-time Automated Graphics
- [( )] Retrieval Application Gateway

---

# 10. AI Assistant in Action

The final application includes an interactive menu.

```text
================================
     SMART WAREHOUSE ASSISTANT
================================

1. View all products
2. Exit
3. Add a product
4. Update product stock
5. Remove a product
6. Search for a product
7. Low stock report
8. Ask Warehouse AI
```

### Example interaction

```text
Choose an option: 8

Ask your warehouse AI assistant:
How many keyboards are in stock?

--- WAREHOUSE AI ANSWER ---

According to the warehouse information,
there are 50 units of keyboards in stock.
```

This demonstrates the integration of warehouse data retrieval and AI-generated answers.

---

# 11. Git and GitHub

Git was used to track changes in the project.

GitHub was used to publish the source code.

### Important Git commands

```bash
git init
git add .
git commit -m "Build Smart Warehouse AI Assistant"
git branch -M main
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```

### Project repository

[Open Smart Warehouse AI Assistant](https://github.com/Sania199/smart-warehouse-ai-assistant)

---

# 12. Project Limitations

This application is an educational prototype.

Current limitations include:

- Inventory is stored in a local JSON file.
- The document store operates in memory.
- BM25 retrieval depends on matching query terms.
- AI answers depend on the retrieved information.
- There is no live connection to SAP EWM.
- There is no multi-user authentication.

---

# 13. Future Development

Possible improvements include:

- Integration with SAP EWM.
- Real-time inventory APIs.
- Web-based warehouse dashboard.
- Barcode scanning.
- Better semantic retrieval.
- Warehouse analytics.
- User authentication.
- Automated inventory notifications.

---

# 14. Learning Outcomes

After completing this project, learners should understand:

- Python programming fundamentals.
- Functions, loops and dictionaries.
- JSON data handling.
- Inventory management logic.
- Haystack document stores.
- BM25 retrieval.
- Local LLM integration.
- Retrieval-Augmented Generation.
- Git and GitHub workflows.

---

# 15. Final Assessment

## Question 1

Which file stores the warehouse inventory?

- [( )] README.md
- [(X)] warehouse.json
- [( )] warehouse_ai.py

## Question 2

Which model is used for AI responses?

- [( )] BERT
- [(X)] Llama 3
- [( )] ResNet

## Question 3

Which component retrieves relevant documents?

- [( )] Ollama
- [(X)] BM25 Retriever
- [( )] JSON

## Question 4

Which technology hosts the project repository?

- [( )] Python
- [( )] Haystack
- [(X)] GitHub

## Question 5

Is the current project connected to a live SAP EWM system?

- [( )] Yes
- [(X)] No

---

# 16. Conclusion

The Smart Warehouse AI Assistant demonstrates how Python, Haystack, BM25, Ollama and Llama 3 can be combined to develop an AI-supported warehouse application.

The project provides a practical foundation for understanding information retrieval, local language models and AI-assisted warehouse management.

**Project Author:** Sania

**Source Code:**  
[GitHub Repository](https://github.com/Sania199/smart-warehouse-ai-assistant)

**Thank you for exploring this project!**
