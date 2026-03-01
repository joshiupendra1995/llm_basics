import ollama

#restrict user to use only 10 chars as input plus in response the token limit should be 10
MAX_CHARS = 10

while True:
    user_input = input("You: ")

    if len(user_input) > MAX_CHARS:
        print(f"Input too long! Max {MAX_CHARS} characters allowed.")
        continue

    response = ollama.chat(
        model='llama3',
        messages=[{"role": "user", "content": user_input}],
        options={
            "num_predict": MAX_CHARS
        }
    )

    print("AI:", response['message']['content'])