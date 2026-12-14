import ollama

prompt = "Write a poem about the beauty of nature."

response = ollama.chat(
    model="llama2", 
    messages=[{"role": "user", "content": prompt}]
    )

print(f"\n\n User: {prompt}")
print(f"\n Assistant: {response['choices'][0]['message']['content']}\n")

