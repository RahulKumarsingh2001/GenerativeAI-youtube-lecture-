"""
 In this code snippet
 You can see which models are avaliable for content generation
 and which models are not available for content generation.
 
 with help of Gemini API key
 
"""            

import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
models = genai.list_models()

for m in models:
    if "generateContent" in getattr(m, "supported_generation_methods", []):
        print(f"Valid: {m.name}")
    else:
        print(f"skip: {m.name} | Support: {getattr(m, 'supported_generation_methods', None)}")
        
          
          
