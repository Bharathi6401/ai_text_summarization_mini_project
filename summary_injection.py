

import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"

conversation_summary = "User's name is Jaya. She is learning Python."

messages = [
    {
        "role": "system",
        "content": "You are a friendly AI assistant."
    },
    {
        "role": "user",
        "content": "What is my name?"
    }
]

chat_messages = messages.copy()

if conversation_summary:
    chat_messages.insert(
        1,
        {
            "role": "system",
            "content": (
                f"Previous conversation summary:\n"
                f"{conversation_summary}"
            )
        }
    )

response = client.chat.completions.create(
    model=MODEL,
    messages=chat_messages
)

print(response.choices[0].message.content)
# Remember:
# - messages.copy() creates a separate list.
# - insert(1, ...) inserts the summary after the original system message.
# - The LLM receives the summary along with the current conversation.
# - The summary is not automatically saved by Groq.