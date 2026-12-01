import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"
# Conversation Memory – Python Code Revision
# 1. Python message history (short-term memory)
# Concept: Store previous user and assistant messages in a Python list and send the entire conversation history to the LLM.

# Code: 01_message_history.py

messages = [
    {
        "role": "system",
        "content": "You are a friendly AI assistant."
    }
]

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages
    )

    result = response.choices[0].message.content

    messages.append({
        "role": "assistant",
        "content": result
    })

    print("AI:", result)
# Remember:
# - messages stores conversation history.
# - append() adds new messages.
# - The LLM receives previous messages along with the latest message.
# - Memory disappears when the Python program restarts.
