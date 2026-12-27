import requests

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/todos/1",
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    print("Task:", data["title"])

except requests.exceptions.RequestException as error:
    print("Something went wrong:", error)
