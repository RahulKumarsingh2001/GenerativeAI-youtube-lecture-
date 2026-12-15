import warnings
warnings.filterwarnings('ignore')

from llm_client import get_llm_response



print("---- stateful chatbot (with Memory) ----")
print("Type 'exit' to quit the chatbot.\\n")

chat_history = []

while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        break
    
    chat_history.append({"role": "user", "content": user_input})
    
    MAX_HISTORY_LENGTH = 5
    
    response = get_llm_response(chat_history[-MAX_HISTORY_LENGTH:])
    print("Chatbot:", response)
    
    chat_history.append({"role": "assistant", "content": response})