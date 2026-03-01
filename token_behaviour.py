import ollama

response_5 = ollama.chat(
    model='llama3',
    messages=[
        {"role": "user", "content": "Explain microservices in 5 words"}
    ]
)

response_50 = ollama.chat(
    model='llama3',
    messages=[{
        "role": "user", "content": "Explain microservices in 50 words"
    }])


print(response_5["message"]["content"])
print(response_50["message"]["content"])

#more words more tokens used and more tokens means slow response + more cost