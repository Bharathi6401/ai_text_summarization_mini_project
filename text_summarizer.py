
import os
from dotenv import load_dotenv
from openai import (
    OpenAI,
    RateLimitError,
    AuthenticationError,
    APIConnectionError,
    APITimeoutError,
    NotFoundError
)

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"


def summarize_text(text, length):
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        f"Create a {length} summary of the given text. "
                        "Use simple and clear English. "
                        "Preserve important information."
                    )
                },
                {
                    "role": "user",
                    "content": text
                }
            ],
            temperature=0.3
        )

        summary = response.choices[0].message.content

        if not summary or not summary.strip():
            print("The API returned an empty summary.")
            return None

        return summary

    except RateLimitError:
        print("API rate limit exceeded. Try again later!")
        return None

    except AuthenticationError:
        print("Invalid API Key. Please check your .env file.")
        return None

    except NotFoundError:
        print("Model not found. Please check the model name.")
        return None

    except APITimeoutError:
        print("The API request timed out. Please try again.")
        return None

    except APIConnectionError:
        print("Unable to connect. Check your internet connection.")
        return None
