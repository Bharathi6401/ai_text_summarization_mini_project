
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

# Usage tracking
usage_stats = {
    "input_tokens": 0,
    "output_tokens": 0,
    "total_tokens": 0,
    "total_cost": 0.0
}

# Practice prices per 1 million tokens (not actual Groq prices)
INPUT_PRICE = 0.10
OUTPUT_PRICE = 0.40


def calculate_api_cost(input_tokens, output_tokens):
    input_cost = (input_tokens / 1_000_000) * INPUT_PRICE
    output_cost = (output_tokens / 1_000_000) * OUTPUT_PRICE

    return input_cost + output_cost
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
        usage = response.usage

        total_cost = calculate_api_cost(
            usage.prompt_tokens,
            usage.completion_tokens
        )

        # Update cumulative usage
        usage_stats["input_tokens"] += usage.prompt_tokens
        usage_stats["output_tokens"] += usage.completion_tokens
        usage_stats["total_tokens"] += usage.total_tokens
        usage_stats["total_cost"] += total_cost

        # Display current request usage
        print("\nCurrent Request Usage:")
        print("Input tokens:", usage.prompt_tokens)
        print("Output tokens:", usage.completion_tokens)
        print("Total tokens:", usage.total_tokens)
        print("Estimated cost: $", total_cost)

        # Display cumulative usage
        print("\nCumulative Usage:")
        print("Total input tokens:", usage_stats["input_tokens"])
        print("Total output tokens:", usage_stats["output_tokens"])
        print("Total tokens:", usage_stats["total_tokens"])
        print("Total estimated cost: $", usage_stats["total_cost"])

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
