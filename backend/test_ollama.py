from ollama import chat

response = chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": "Hello! Tell me who you are."
        }
    ]
)

print(response["message"]["content"])