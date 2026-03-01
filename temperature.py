import ollama
temperature=1.0
response = ollama.chat(
    model='llama3',
    messages=[{"role": "user", "content": "Write a tagline for a salesgroup"}],
    options={"temperature": temperature}
)

print("Temp 0:", response['message']['content'])

#temperature controls randomness in token selection
#if we keep the temp 0 it will return same response always
# higher the temp more creative and random answers would be returned