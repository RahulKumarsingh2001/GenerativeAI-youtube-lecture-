"""
In this code snippet, 
you can see how to use OpenAI API key to generate content using local models.
"""


import os
from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

prompt = "explain transformer arch. in simple english words in short"

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages = [{"role": "user", "content": prompt}],
    max_tokens=100
)

print(f"\n\n User: {prompt}")
print(f"\n Assistant: {response.choices[0].message.content}\n")