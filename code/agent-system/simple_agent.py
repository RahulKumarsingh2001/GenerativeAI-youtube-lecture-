import json
from llm_client import get_llm_response
import random


print("--- Simple Multi AI Agent System ---")
print("Type 'exit' to quit the program.")

# Define tools
def get_wether(location):
    wether_opt = [f"the weather in {location} is 35°C and sunny", f"the weather in {location} is 16°C and Pleasant"]
    return random.choice(wether_opt)

def suggest_activity(wether):
    if "hot" in wether.lower() or "35" in wether:
        return "Stay indoors and do some Yoga and light exercises."
    else:
        return "GO to gym and do some heavy exercises."
    
def calorie_estimator(activity):
    if "yoga" in activity.lower():
        return "You will burn approximately 200 calories."
    elif "gym" in activity.lower():
        return "You will burn approximately 500 calories."
    else:
        return "Calories burned: approximately 50 calories."
    

# Register tools
tools = {
    "weather": get_wether,
    "activity": suggest_activity,
    "calories": calorie_estimator
}    

SYSTEM_PROMPT = """
You are a multi-agent system you can help to planning a day
You must solved the user problem step by step using the tools you have.
Abaliable tools:
1. weather: Get the weather information for a given location.
2. activity: Suggest an activity based on the weather.
3. calories: Estimate the calories burned for a given activity.

Rules:
- Think step by step
- used tools when needed
- You can call multiple tools in sequence to solve the problems
- Used previous result to solve the next step

RESPONSE FORMATE:
    You only respond in JSON formate
    {
        "action": "tool_name",
        "input": "input_for_tool"
    }
    
    final response:
    {
        "final_answer": "Complete answer"
    }
    
Important notes:
- Do not give a response in markdown format.    
"""



# Agent loop
while True:
    user_input = input("\nUser: ")
    
    if user_input.lower() == "exit":
        break
    
    context = user_input
    step = 1
    while True:
        print(f"\n ----- Step {step} -----")
        
        message = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": context}
        ]
        
        response = get_llm_response(message)
        print(f"\nAgent: {response}")
        
        clean = response.replace("```json", "").replace("```", "").strip()
        
        try:
            data = json.loads(clean)
            if "final_answer" in data:
                print(f"\nFinal Answer: {data['final_answer']}")
                break
            # tool calling
            action = data.get("action")
            tool_input = data.get("input","")
            
            if action in tools:
                print(f"\nCalling tool '{action}' with input: {tool_input}")
                result = tools[action](tool_input)
                print(f"Tool '{action}' returned: {result}")
                context += f"\n Result from tool {action} is {result}"
            else:
                print(f"Error: Unknown action '{action}'.")
                break
        except:
            print("Error: Invalid JSON response from the agent.")
            break
        
        step += 1    