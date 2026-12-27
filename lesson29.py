import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/todos",
    timeout=10
)

response.raise_for_status()

tasks = response.json()

for task in tasks:
    if task["completed"] == True:
        print("Completed task:", task["title"])