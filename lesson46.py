from haystack_integrations.components.generators.ollama import OllamaChatGenerator
from haystack.dataclasses import ChatMessage

generator = OllamaChatGenerator(model="llama3:latest")

messages = [
    ChatMessage.from_user("What is SAP EWM? Explain in simple English.")
]

result = generator.run(messages=messages)

print("\nLlama 3 says:")
print(result["replies"][0].text)
