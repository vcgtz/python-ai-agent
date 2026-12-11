from openai import OpenAI

MODEL = "gpt-6-luna"

client = OpenAI()

while True:
    user_input = input("you -> harness: ")
    messages = [{"role": "user", "content": user_input}]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
    )

    reply = response.choices[0].message
    print(f"harness -> you: {reply.content}")
