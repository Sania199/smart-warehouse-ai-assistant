import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/todos",
    timeout=10
)

response.raise_for_status()

tasks = response.json()

completed_count = 0

for task in tasks:
    if task["completed"]:
        completed_count += 1

print("Total tasks:", len(tasks))
print("Completed tasks:", completed_count)
print("Incomplete tasks:", len(tasks) - completed_count)
