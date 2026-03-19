import sys
sys.path.append(r"c:\Users\pc\Desktop files\major project")
import cohere
from dotenv import dotenv_values

env_vars = dotenv_values(".env")
CohereAPIKey = env_vars.get("CohereAPIKey")
co = cohere.Client(api_key=CohereAPIKey)

try:
    print("Testing 'command-r-plus-08-2024'")
    response = co.chat(
        model="command-r-plus-08-2024",
        message="open notepad",
        temperature=0.7,
        connectors=[]
    )
    print("Success:", response.text)
except Exception as e:
    print("Error:", e)

try:
    print("\nTesting 'command'")
    response = co.chat(
        model="command",
        message="open notepad",
        temperature=0.7,
        connectors=[]
    )
    print("Success:", response.text)
except Exception as e:
    print("Error:", e)
