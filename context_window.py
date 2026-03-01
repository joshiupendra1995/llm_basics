import ollama

messages = [
    {"role": "user", "content": "My name is Upendra."},
    {"role": "assistant", "content": "Nice to meet you Upendra!"},
    {"role": "user", "content": "What is my name?"}
]

response = ollama.chat(model='llama3', messages=messages)
print(response['message']['content'])
#it remembers me as the conversation was passed now if we removed the previous conversation and then ask it wont be able to answer
#LLM does not remember it only know something inside the context window