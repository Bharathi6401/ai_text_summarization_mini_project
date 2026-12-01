import json

# Load existing memory
with open("memory.json", "r") as file:
    memory = json.load(file)

new_interest = input("Enter your new interest: ")
memory["interests"].append(new_interest)

with open("memory.json", "w") as file:
    json.dump(memory, file, indent=4)

print("Memory updated successfully!")
print("Loaded memory:", memory)
