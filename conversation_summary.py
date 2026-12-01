
import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"
# 3. Conversation summarization
# Concept: Ask the LLM to summarize older conversations so important information can be preserved in a shorter form.

# Code: 03_conversation_summary.py

def summarize_conversation(old_messages, previous_summary):

    summary_prompt = [
        {
            "role": "system",
            "content": (
                "Summarize important facts from the conversation. "
                "Preserve names, preferences, and goals. "
                "Do not invent facts."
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


conversation_summary = ""

old_messages = [
    {"role": "user", "content": "My name is Jaya."},
    {"role": "assistant", "content": "Nice to meet you, Jaya!"},
    {"role": "user", "content": "I am learning Python."}
]

conversation_summary = summarize_conversation(
    old_messages,
    conversation_summary
)

print(conversation_summary)
# Remember:
# - old_messages → older conversation.
# - previous_summary → previously generated summary.
# - LLM combines old information and new information.
# - Summary is shorter than the original conversation.
# 4. Summary injection into prompts
# Concept: Add the generated summary to the next API request so the LLM can use older information.