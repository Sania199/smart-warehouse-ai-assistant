import requests

response = requests.get("https://jsonplaceholder.typicode.com/todos/1")

data = response.json()

print("Task ID:", data["id"])
print("Task:", data["title"])
print("Completed:", data["completed"])