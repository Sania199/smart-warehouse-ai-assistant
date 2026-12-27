import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/todos",
    timeout=10
)

response.raise_for_status()

tasks = response.json()

for task in tasks[:5]:
    print("Task ID:", task["id"])
    print("Task:", task["title"])
    print("Completed:", task["completed"])
    print("-------------------")
