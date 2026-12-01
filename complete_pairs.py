
# 5. Keeping complete user/assistant pairs
# Concept: Keep the latest two complete conversation turns instead of accidentally retaining an incomplete pair.

# Code: 05_complete_pairs.py

messages = [
    {"role": "system", "content": "You are a friendly AI."},

    {"role": "user", "content": "My name is Jaya."},
    {"role": "assistant", "content": "Nice to meet you!"},

    {"role": "user", "content": "I like Python."},
    {"role": "assistant", "content": "Python is great!"},

    {"role": "user", "content": "I am learning AI."},
    {"role": "assistant", "content": "That's wonderful!"}
]

# Keep system message separately
system_message = messages[0]

# Get conversation history
conversation_messages = messages[1:]

# Keep the latest two complete pairs
recent_pairs = conversation_messages[-4:]

# Rebuild the message history
messages = [system_message] + recent_pairs

print(messages)
# Remember: This example assumes the history contains complete pairs and the last four messages begin at a user-message boundary. 
# For production code, validate roles and trim only at complete-turn boundaries.