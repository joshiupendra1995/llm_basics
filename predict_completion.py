import ollama

response = ollama.chat(
    model='llama3:latest',
    messages=[
        {"role": "user", "content": "The capital of France is P"}
    ]
)

print(response['message']['content'])