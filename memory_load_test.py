import json
with open ("memory.json","r")as file:
    memory=json.load(file)

print("Loaded memory:")
print(memory)

print("Name:", memory["name"])
print("Goal:", memory["goal"])