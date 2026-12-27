

\# Smart Warehouse AI Assistant



A Python-based warehouse management application built with Haystack and Llama 3.



\## Project Overview



This project allows users to manage warehouse inventory and ask questions using a local AI model.



\## Features



\- View all warehouse products

\- Add new products

\- Update product stock

\- Remove products

\- Search for products

\- Generate low-stock reports

\- Ask warehouse questions using AI

\- Save inventory permanently in JSON



\## Technologies Used



\- Python

\- Haystack 3

\- Ollama

\- Llama 3

\- JSON

\- Retrieval-Augmented Generation (RAG)



\## How It Works



1\. Warehouse inventory is loaded from `warehouse.json`.

2\. Haystack converts inventory records into documents.

3\. BM25 retrieves relevant warehouse information.

4\. Llama 3 generates a natural-language answer.

5\. Inventory changes are saved in the JSON file.



\## Installation



Install the required packages:



```bash

pip install haystack-ai ollama-haystack

```



Install Ollama and download the Llama 3 model:



```bash

ollama pull llama3

```



Run the application:



```bash

python warehouse\_ai.py

```



\## Project Structure



```text

haystack-learning/

│

├── warehouse\_ai.py

├── warehouse.json

├── README.md

└── .venv/

```



\## Future Improvements



\- Connect with SAP EWM

\- Add a web-based dashboard

\- Add warehouse analytics

\- Improve AI retrieval accuracy

\- Integrate real warehouse APIs



\## Author



Sania



\## Project Purpose



A learning project demonstrating Python programming, warehouse inventory management, Haystack retrieval, and local AI integration.



