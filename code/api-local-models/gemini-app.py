"""
In this code snippet
You can see how to generate content using Gemini API key
"""


import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()


genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-3.5-flash-lite")

prompt = "explain what is LLM in simple words under 50 words"

response = model.generate_content(prompt)

print(f"\n\n User: {prompt}")
print(f"\n Assistant: {response.text}\n")