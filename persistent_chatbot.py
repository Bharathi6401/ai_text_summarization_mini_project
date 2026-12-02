

import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"
MEMORY_FILE = "memory.json"


def load_memory():

    default_memory = {
        "name": "",
        "goal": "",
        "interests": []
    }

    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r") as file:
                memory = json.load(file)

                # 1. Validate dictionary structure
                if not isinstance(memory, dict):
                    print("Invalid memory structure.")
                    return default_memory

                # 2. Track corrections
                memory_updated = False

                # 3. Validate individual fields
                if not isinstance(memory.get("name"), str):
                    memory["name"] = ""
                    memory_updated = True

                if not isinstance(memory.get("goal"), str):
                    memory["goal"] = ""
                    memory_updated = True

                if not isinstance(memory.get("interests"), list):
                    memory["interests"] = []
                    memory_updated = True
                valid_interests = [
                        interest.strip()
                        for interest in memory["interests"]
                        if isinstance(interest, str) and interest.strip()
               ]

                if valid_interests != memory["interests"]:
                    memory["interests"] = valid_interests
                    memory_updated = True

                # 4. Save only if corrections happened
                if memory_updated:
                    save_memory(memory)

                return memory

        except json.JSONDecodeError:
            print("Error: Memory file is corrupted. Resetting memory.")
            return default_memory

    return default_memory

# 2. Save memory
def save_memory(memory):
    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=4)

    print("Memory saved successfully!")

#3.Update memory with validation and confirmation
def update_memory(memory, key, value):

    # 1. Validate allowed keys
    allowed_keys = ["name", "goal", "interests"]

    if key not in allowed_keys:
        print("Invalid memory field.")
        return

    # 2. Validate value
    if not isinstance(value, str) or not value.strip():
        print("Invalid or empty memory value.")
        return

    # 3. Update memory
    if key == "interests":
        if not isinstance(memory["interests"], list):
            print("Invalid interests format.")
            return

        if value.lower() not in [
            interest.lower() for interest in memory["interests"]
        ]:
            memory["interests"].append(value)
            save_memory(memory)
        else:
            print(f"{value} already exists in your interests.")

    elif key == "goal":
        memory["goal"] = value
        save_memory(memory)


# 4. Build system prompt using saved memory
def build_system_prompt(memory):

    name = memory["name"]
    goal = memory["goal"]
    interests = memory["interests"]

    interests_text = ", ".join(interests)

    prompt = f"""
    You are a friendly AI assistant.

    User information:
    name: {name}
    goal: {goal}
    interests: {interests_text}

    Use this information when relevant.
    Do not invent personal information.
    """

    return prompt


# 5. Detect memory update requests using LLM
def detect_memory_update(user_input):

    prompt = f"""
    Identify whether the user wants to update their saved personal memory.

    User message: {user_input}

    Return only a valid JSON object with these keys:
    action and value.

    Allowed actions:

    If the user wants to add an interest:
        action = "add_interest"

    If the user wants to remove an interest:
        action = "remove_interest"

    If the user wants to change their goal:
        action = "update_goal"

    If there is no memory update request:
        action = "none"

    For action "none", value should be an empty string.
    """

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )

        content = response.choices[0].message.content

        # Check empty response
        if not content:
            print("AI returned an empty response.")
            return "none", None

        # Parse JSON safely
        try:
            result = json.loads(content)
        except json.JSONDecodeError:
            print("Invalid JSON received from AI.")
            return "none", None

        # Ensure the response is a JSON object
        if not isinstance(result, dict):
            print("Invalid response format.")
            return "none", None

        # Extract values
        action = result.get("action")
        value = result.get("value")

        # Validate action
        allowed_actions = [
            "add_interest",
            "remove_interest",
            "update_goal",
            "none"
        ]

        if not isinstance(action, str) or action not in allowed_actions:
            print("Invalid action received from AI.")
            return "none", None

        # Normal chat message: no memory update needed
        if action == "none":
            return "none", None

        # Validate value
        if not isinstance(value, str):
            print("Invalid value type.")
            return "none", None

        value = value.strip()

        if not value:
            print("Memory value cannot be empty.")
            return "none", None

        return action, value

    except Exception as error:
        print(f"Memory detection error: {error}")
        return "none", None


# 6. Ask confirmation and update memory
def confirm_memory_update(action, value):

    print(f"Proposed memory update: {action} - {value}")

    confirmation = input(
        "Do you want to save this change? (yes/no): "
    )

    if confirmation.strip().lower() != "yes":
        print("Memory update cancelled.")
        return

    memory = load_memory()

    if action == "add_interest":

        update_memory(memory, "interests", value)

    elif action == "update_goal":

        update_memory(memory, "goal", value)

    elif action == "remove_interest":

        matching_interest = next(
            (
                interest
                for interest in memory["interests"]
                if interest.lower() == value.lower()
            ),
            None
        )

        if matching_interest:
            memory["interests"].remove(matching_interest)
            save_memory(memory)
            print(f"{matching_interest} removed from your interests.")

        else:
            print(f"{value} is not in your interests.")


# 7. Main chatbot
def chat():

    memory = load_memory()

    system_prompt = build_system_prompt(memory)

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    while True:

        user_input = input("You: ")

        if user_input.lower().strip() == "exit":
            print("Goodbye!")
            break

        # Detect memory update
        action, value = detect_memory_update(user_input)

        if action != "none":

            confirm_memory_update(action, value)

            # Reload updated memory
            memory = load_memory()

            # Refresh system prompt
            messages[0]["content"] = build_system_prompt(memory)

            continue

        # Normal chatbot conversation
        messages.append({
            "role": "user",
            "content": user_input
        })

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=messages
            )

            assistant_reply = response.choices[0].message.content

            if not assistant_reply:
                print("AI returned an empty response.")
                continue

            print("AI response:", assistant_reply)

            messages.append({
                "role": "assistant",
                "content": assistant_reply
            })

        except Exception as error:
            print(f"Chatbot error: {error}")


if __name__ == "__main__":
    chat()
# import json
# import os
# from unittest import result
# from dotenv import load_dotenv
# from openai import OpenAI
# load_dotenv()


# client=OpenAI(api_key=os.getenv("GROQ_API_KEY"),base_url="https://api.groq.com/openai/v1")
# MODEL = "openai/gpt-oss-20b"
# MEMORY_FILE="memory.json"

# def load_memory():
#     if os.path.exists(MEMORY_FILE):
#         with open(MEMORY_FILE,"r") as file:
#             return json.load(file)
#     return {
#         "name":"",
#         "goal":"",
#         "interests":[],
#     }
# memory = load_memory()

# print("Loaded memory:")
# print(memory)


# def save_memory(memory):
#     with open(MEMORY_FILE,"w")as file:
#         json.dump(memory,file,indent=4)
#     print("Memory saved successfully!")

# memory=load_memory()
# memory["name"]="Jaya"
# save_memory(memory)

# memory = load_memory()


# def update_memory(memory, key, value):

#     if key == "interests":
#         if value not in memory["interests"]:
#             memory["interests"].append(value)

#     else:
#         memory[key] = value

#     save_memory(memory)

# memory=load_memory()  
# update_memory(memory, "interests", "FastAPI")
# update_memory(memory, "goal", "Become an AI Application Engineer")

# print(memory)

# def build_system_prompt(memory):
#     name=memory["name"]
#     goal=memory["goal"]
#     interests=memory["interests"]
#     interests_text=",".join(interests)
#     prompt = f"""
#             You are a friendly AI assistant.

#             User information:
#             name:{name}
#             goal:{goal}
#             interests:{interests_text}
#             """
#     return prompt

# memory=load_memory()
# system_prompt=build_system_prompt(memory)
# print(system_prompt)

# def detect_memory_update(user_input):
#     prompt = f"""
#     Identify whether the user wants to update their saved personal memory.

#     User message: {user_input}

#     Return the result as JSON.
#     If the user wants to add an interest:
#     action = "add_interest"

#     If the user wants to remove an interest:
#         action = "remove_interest"

#     If the user wants to change their goal:
#         action = "update_goal"

#     If there is no memory update request:
#         action = "none"

#     Return only JSON with these keys:
#     action and value.
#         """
#     response = client.chat.completions.create(
#         model=MODEL,
#         messages=[{"role": "user", "content": prompt}],
#         response_format={"type": "json_object"}
#     )
#     result=json.loads(response.choices[0].message.content)
#     content = response.choices[0].message.content

#     # 1. Check empty response
#     if not content:
#         print("AI returned an empty response.")
#         return "none", None

#     # 2. Validate JSON
#     try:
#         result = json.loads(content)
#     except json.JSONDecodeError:
#         print("Invalid JSON received from AI.")
#         return "none", None

#     # 3. Extract values
#     action = result.get("action")
#     value = result.get("value")
#     if not action or not value:
#         print("Invalid memory update details.")
#         return "none", None
#     if not isinstance(value, str):
#         print("Invalid value type.")
#         return "none", None
#     if not value.strip():
#         print("Memory value cannot be empty.")
#         return "none", None
#     # 4. Validate action
#     allowed_actions = [
#     "add_interest",
#     "remove_interest",
#     "update_goal",
#     "none"
#     ]

#     if action not in allowed_actions:
#         print("Invalid action received from AI.")
#         return "none", None

#     if action == "none":
#         return "none", None

#     return action, value

# def confirm_memory_update(action, value):
#     print(f"Proposed memory update: {action} - {value}")
#     confirmation = input("Do you want to save this change? (yes/no): ")

#     if confirmation.lower() == "yes":
#         memory = load_memory()

#         if action == "add_interest":
#             update_memory(memory, "interests", value)

#         elif action == "update_goal":
#             update_memory(memory, "goal", value)

#         elif action == "remove_interest":
#             if value.lower() in [interest.lower() for interest in memory["interests"]]:
#                 memory["interests"].remove(value)
#                 save_memory(memory)
#                 print(f"{value} removed from your interests.")
#             else:
#                 print(f"{value} is not in your interests.")

#     else:
#         print("Memory update cancelled.")



# def chat():
#     memory=load_memory()
#     system_prompt=build_system_prompt(memory)
#     messages=[{"role":"system","content":system_prompt}]
#     while True:
#         user_input=input("You: ")
#         if user_input.lower()== "exit":
#             print("Goodbye!")
#             break
#         action, value = detect_memory_update(user_input)

#         if action != "none":
#             confirm_memory_update(action, value)

#             memory = load_memory()
#             messages[0]["content"] = build_system_prompt(memory)

#             continue
#         messages.append({"role":"user","content":user_input})
#         response=client.chat.completions.create(model=MODEL, messages=messages)
#         assistant_reply=response.choices[0].message.content

#         print("AI response:",assistant_reply)
#         messages.append({"role":"assistant","content":assistant_reply})

# if __name__=="__main__":
#     chat()
