import json 
from llm_client import get_llm_response
from datetime import datetime

print("----- Tool enabled Chatbot -----")
print("Type 'exit' to quit the chatbot.")


# Step1: Define tools
def calculation(expression):
    try:
        return str(eval(expression))
    except:
        return "Error: Invalid expression"
    

def get_wether(city):
    return f"Weather in {city}: 25°C, Sunny"  


def get_current_time():
    now = datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")



# Tools registration
TOOLS = {
    "calculator": calculation,
    "wether": get_wether,
    "time": get_current_time
}


# Step2: System prompt
SYSTEM_PROMPT = """
You are a helpful assistant. You can use the following tools:
- calculator: Perform basic arithmetic operations.
- wether: Get the current weather for a given city.
- time: Get the current time.

When tool are needed then you can respond this JSON formate
{
    "tool": "<tool_name>",
    "input": "<input_for_tool>"
}

If you don't need any tool, you can respond with a normal text message.
"""


# Step3: Chat loop
while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break
    
    message = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input}
    ]
    
    response = get_llm_response(message)
    print(f"\n Raw Response: {response}")
    
    clean = response.replace("```json", "").replace("```", "").strip()
    
    try:
        data = json.loads(clean)
        tool = data["tool"]
        tool_input = data.get("input", "")
        
        if tool in TOOLS:
            print(f"\nUsing tool: {tool}")
            result = TOOLS[tool](tool_input) if tool_input else TOOLS[tool]()
            print(f"Tool Result: {result}")
            
            # Ask the LLM to generate a final response based on the tool result
            final = get_llm_response([
                {"role": "user", "content": f"user asked {user_input}, Tools response {result}"}
            ])
            print(f"AI: {final}")
        else:
            print(f"AI: {response}")
    except:
        print(f"AI: {response}")        