import ollama

response = ollama.chat(
    model='llama3',
    messages=[{"role": "user", "content": "Who is the CEO of google 2027?"}]
)

print(response['message']['content'])

#the answer prediction for future data cannot be found with LLM as it has been trained on past data
#so sometimes it will hallucinate and give some random response which make look confident, but it would be wrong answer.