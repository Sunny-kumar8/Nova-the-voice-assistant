import sys
from groq import Groq
from dotenv import dotenv_values

env_vars = dotenv_values(".env")
GroqAPIKey = env_vars.get("GroqAPIKey")
client = Groq(api_key=GroqAPIKey)

try:
    print("\nTesting 'llama-3.3-70b-versatile' on Groq...")
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "hi"}],
        max_tokens=10,
    )
    print("Success:", completion.choices[0].message.content)
except Exception as e:
    print("Error:", e)

