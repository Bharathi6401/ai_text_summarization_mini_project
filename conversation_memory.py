

import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"

messages = [
    {"role": "system", "content": "You are a friendly AI assistant."}
]
conversation_summary = ""
def summarize_conversation(old_messages, previous_summary):

    summary_prompt = [
        {
            "role": "system",
            "content": (
                "Summarize the important facts from this conversation. "
                "Preserve the user's name, preferences, goals, and important details. "
                "Keep the summary short, but never remove important facts "
                "from the previous summary. Combine previous information "
                "with new information. Do not invent facts."
            )
        },
        {
            "role": "user",
            "content": f"""
Previous summary:
{previous_summary}

Older conversation:
{old_messages}

Create an updated summary.
"""
        }
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=summary_prompt
    )

    return response.choices[0].message.content
# response=client.chat.completions.create(
#     model=MODEL,
#     messages=messages,

# )
# result=response.choices[0].message.content
# print(result)
while True:

    user_input=input("tell me something:")

    if user_input.lower() =="exit":
        break

    messages.append({"role": "user", "content": user_input})
    chat_messages = messages.copy()

    if conversation_summary:
        chat_messages.insert(
            1,
            {
                "role": "system",
                "content": f"Previous conversation summary:\n{conversation_summary}"
            }
        )

    response = client.chat.completions.create(
            messages=chat_messages,
            model=MODEL
        )
    result=response.choices[0].message.content
    messages.append({"role":"assistant","content": result})
    if len(messages) > 5:

        old_messages = messages[1:-4]

        conversation_summary = summarize_conversation(
                old_messages,
                conversation_summary
            )
        print("\nUpdated conversation summary:", conversation_summary)
        recent_messages = messages[1:]

        recent_messages = recent_messages[-4:]

        messages = [messages[0]] + recent_messages
    print("\nMessages currently stored:", len(messages))
    print(result)


   