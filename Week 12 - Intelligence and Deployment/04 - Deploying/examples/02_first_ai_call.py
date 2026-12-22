messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is Python?"}
]

for message in messages:
    print(message["role"])
    print(message["content"])