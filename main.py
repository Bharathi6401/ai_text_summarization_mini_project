import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client=OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL="openai/gpt-oss-20b"
print("AI Text Summarizer is ready!")


def summarize_text(text,length):
    response=client.chat.completions.create(model=MODEL,
            messages=[
                {
                    "role":"system",
                     "content": (f"Create a {length} summary of the given text. " "Use simple and clear English. Preserve important information.")
                },
                {
                    "role":"user",
                    "content":text
                }
            ],
            temperature=0.3
            )
    summary=response.choices[0].message.content
    return summary

print("\nChoose summary length:")
print("1. Short")
print("2. Medium")
print("3. Detailed")

choice = input("Enter your choice (1-3): ")
if choice == "1":
    length = "short"
elif choice == "2":
    length = "medium"
elif choice == "3":
    length = "detailed"
else:
    print("Invalid choice")
    exit()
text = input("Enter the text you want to summarize: ")

if not text.strip():
    print("enter some text")
else:
    result = summarize_text(text,length)

    print("\nOriginal Text:")
    print(text)

    print("\nAI Summary:")
    print(result)

# import os
# from dotenv import load_dotenv
# from openai import OpenAI

# load_dotenv()

# client=OpenAI(
#     api_key=os.getenv("GROQ_API_KEY"),
#     base_url="https://api.groq.com/openai/v1"
# )

# MODEL="openai/gpt-oss-20b"
# print("AI Text Summarizer is ready!")


# def summarize_text(text):
#     response=client.chat.completions.create(model=MODEL,
#             messages=[
#                 {
#                     "role":"system",
#                      "content": "You are a text summarization assistant. Summarize the given text in simple and clear English."
#                 },
#                 {
#                     "role":"user",
#                     "content":text
#                 }
#             ],
#             temperature=0.3
#             )
#     summary=response.choices[0].message.content
#     return summary


# text = input("Enter the text you want to summarize: ")

# if not text.strip():
#     print("enter some text")
# else:
#     result = summarize_text(text)

#     print("\nOriginal Text:")
#     print(text)

#     print("\nAI Summary:")
#     print(result)