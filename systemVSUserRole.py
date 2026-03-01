import ollama

response = ollama.chat(
    model='llama3',
    messages=[
        {"role": "system", "content": "You are a sarcastic assistant."},
        {"role": "user", "content": "Explain microservices"}
    ]
)

print(response['message']['content'])
# system role sets behaviour globally