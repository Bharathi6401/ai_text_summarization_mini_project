import json
import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()


client=OpenAI(api_key=os.getenv("GROQ_API_KEY"),base_url="https://api.groq.com/openai/v1")
MODEL = "openai/gpt-oss-20b"
MEMORY_FILE="memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE,"r") as file:
            return json.load(file)
    return {
        "name":"",
        "goal":"",
        "interests":[],
    }
memory = load_memory()

print("Loaded memory:")
print(memory)


def save_memory(memory):
    with open(MEMORY_FILE,"w")as file:
        json.dump(memory,file,indent=4)
    print("Memory saved successfully!")

memory=load_memory()
memory["name"]="Jaya"
save_memory(memory)

memory = load_memory()


def update_memory(memory, key, value):

    if key == "interests":
        if value not in memory["interests"]:
            memory["interests"].append(value)

    else:
        memory[key] = value

    save_memory(memory)

memory=load_memory()  
update_memory(memory, "interests", "FastAPI")
update_memory(memory, "goal", "Become an AI Application Engineer")

print(memory)

def build_system_prompt(memory):
    name=memory["name"]
    goal=memory["goal"]
    interests=memory["interests"]
    interests_text=",".join(interests)
    prompt = f"""
            You are a friendly AI assistant.

            User information:
            name:{name}
            goal:{goal}
            interests:{interests_text}
            """
    return prompt

memory=load_memory()
system_prompt=build_system_prompt(memory)
print(system_prompt)

def chat():
    memory=load_memory()
    system_prompt=build_system_prompt(memory)
    messages=[{"role":"system","content":system_prompt}]
    while True:
        user_input=input("You: ")
        if user_input.lower()== "exit":
            print("Goodbye!")
            break
        messages.append({"role":"user","content":user_input})
        response=client.chat.completions.create(model=MODEL, messages=messages)
        assistant_reply=response.choices[0].message.content

        print("AI response:",assistant_reply)
        messages.append({"role":"assistant","content":assistant_reply})

if __name__=="__main__":
    chat()