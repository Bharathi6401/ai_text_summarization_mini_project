
from text_summarizer import summarize_text

print("AI Text Summarizer is ready!")

# Choose summary length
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
    raise SystemExit

# Get user input
text = input("Enter the text you want to summarize: ")

# Validate input
if not text.strip():
    print("Please enter some text to summarize.")

else:
    result = summarize_text(text, length)

    if result is not None:
        print("\nOriginal Text:")
        print(text)

        print("\nAI Summary:")
        print(result)

    else:
        print("\nSummary could not be generated.")
