from llm_client import get_llm_response

print("----- Basic Chatbot (No External Knowledge) -----")
print("Type 'exit' to quit the chatbot.\n")

system_prompt = """
You are a helpful assistant.
if you dont know any answer you directly say "I don't know" and do not make up any answer.
"""

while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        break
    
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input}
    ]
    
    response = get_llm_response(messages)
    print("Chatbot:", response)
    print("-"*10, "\n\n")