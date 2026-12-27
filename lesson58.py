
from haystack_integrations.components.generators.ollama import OllamaChatGenerator
from haystack.dataclasses import ChatMessage

generator = OllamaChatGenerator(
    model="llama3:latest",
    timeout=300
)

messages = [
    ChatMessage.from_user(
        "Explain SAP EWM in simple English in 3 sentences."
    )
]

print("Connecting to Llama 3...")

result = generator.run(messages=messages)

print("\n--- AI WAREHOUSE ASSISTANT ---")
print(result["replies"][0].text)
