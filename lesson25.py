import requests

response = requests.get("https://jsonplaceholder.typicode.com/todos/1")

print("Status code:", response.status_code)
print("API data:", response.json())