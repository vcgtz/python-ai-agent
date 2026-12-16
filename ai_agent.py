from openai import OpenAI

from helpers import trace
from tools import TOOLS, run_tool


MODEL = "gpt-6-luna"
client = OpenAI()


def ask_model(messages):
    trace("harness", "model", f"sending {len(messages)} message(s)")
    response = client.chat.completions.create(
        model=MODEL,
        tools=TOOLS,
        messages=messages,
        reasoning_effort="none",
    )

    reply = response.choices[0].message
    messages.append(reply)

    for call in reply.tool_calls or []:
        trace("model", "harness", f"please run {call.function.name}{call.function.arguments}")

    if reply.content:
        trace("model", "harness", f"text reply ({len(reply.content)} characters)")

    return reply


def main():
    messages = []

    while True:
        user_input = input("you -> harness: ")
        messages.append({"role": "user", "content": user_input})

        reply = ask_model(messages)

        while reply.tool_calls:
            for call in reply.tool_calls:
                result = run_tool(call)
                messages.append({"role": "tool", "tool_call_id": call.id, "content": result})

            reply = ask_model(messages)

        print(f"harness -> you: {reply.content}")


if __name__ == "__main__":
    main()
