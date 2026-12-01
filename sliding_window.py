# 2. Sliding-window memory
# Concept: Keep only recent messages to avoid sending the entire conversation history every time.

# Code: 02_sliding_window.py
# 1. What is a sliding window?
# Imagine you're reading a book, but you can only keep the latest 4 lines in your notebook.

# Whenever you read a new line:
# - Add the new line.
# - Remove the oldest line.
# - Keep only the latest 4 lines.
# That is the basic idea of a sliding window.

# In AI, instead of sending the entire conversation history to the LLM, we send only the most recent messages.
# Example conversation history
messages = [
    {"role": "system", "content": "You are a friendly AI."},
    {"role": "user", "content": "My name is Jaya."},
    {"role": "assistant", "content": "Nice to meet you!"},
    {"role": "user", "content": "I like Python."},
    {"role": "assistant", "content": "Python is great!"},
    {"role": "user", "content": "I am learning AI."},
    {"role": "assistant", "content": "That's wonderful!"}
]

# Keep the system message
system_message = messages[0]

# Get conversation messages
recent_messages = messages[1:]

# Keep latest four messages
recent_messages = recent_messages[-4:]

# Combine them
messages = [system_message] + recent_messages

print(messages)
# Remember:
# - messages[0] → system message.
# - messages[1:] → all conversation messages except system.
# - recent_messages[-4:] → latest four messages.
# - This simple slicing works correctly when the retained boundary falls between complete turns. It does not guarantee pair preservation for arbitrary histories.