import cohere
from rich import print
from dotenv import dotenv_values
from datetime import datetime

env_vars = dotenv_values(".env")
CohereAPIKey = env_vars.get("CohereAPIKey")

co = cohere.Client(api_key=CohereAPIKey)

funcs = [
    "exit", "general", "realtime", "open", "close", "play",
    "generate image", "system", "content", "google search",
    "youtube search", "reminder"
]

history = [
    {"role": "USER", "message": "How are you?"},
    {"role": "CHATBOT", "message": "general How are you?"},
    {"role": "USER", "message": "do you like pizza?"},
    {"role": "CHATBOT", "message": "general do you like pizza?"},
    {"role": "USER", "message": "open chrome ,general tell me about mahatma gandhi."},
    {"role": "CHATBOT", "message": "open chrome ,general tell me about mahatma gandhi."},
    {"role": "USER", "message": "open chrome and firefox"},
    {"role": "CHATBOT", "message": "open chrome, open firefox"},
    {"role": "USER", "message": "what is today's date and by the way remind me that i have a dancing performance on 5th aug at 11 pm"},
    {"role": "CHATBOT", "message": "general what is today's date? , reminder 11:00pm 5th aug dancing performance"},
    {"role": "USER", "message": "chat with me."},
    {"role": "CHATBOT", "message": "general chat with me."},
]

preamble = f"You are a very accurate task routing AI. Given the user query and chat history, classify the intent and return a comma-separated list of tasks. The supported task prefixes are: {', '.join(funcs)}. Output ONLY the tasks prefixed with the function string (e.g., 'open chrome'). Never explain or output conversational text."

def FirstLayerDMM(prompt: str = "test"):
    prompt_lower = prompt.lower()
    # Call the non-streaming version of chat
    if "date" in prompt_lower:
        today = datetime.now().strftime("%B %d, %Y")
        return [f"general today's date is {today}"]

    # Handle time
    if "time" in prompt_lower:
        current_time = datetime.now().strftime("%I:%M %p")
        return [f"general the current time is {current_time}"]
    
    if "day" in prompt_lower and "current day" in prompt_lower:
        current_day = datetime.now().strftime("%A")
        return [f"general today is {current_day}"]
    
    try:
        response = co.chat(
            model="command-r-plus-08-2024",
            message=prompt,
            temperature=0.7,
            chat_history=history,
            connectors=[],
            preamble=preamble
        )
        print("RAW RESPONSE:", response.text)
        response_text = response.text.replace("\n", "")
        raw_tasks = [i.strip() for i in response_text.split(",")]
    except Exception as e:
        print(f"Error in Cohere API: {e}")
        return ["general I'm having trouble connecting to my brain right now."]

    matched_tasks = []
    for task in raw_tasks:
        for func in funcs:
            if task.startswith(func):
                matched_tasks.append(task)
                break

    # Recursively retry if undecided
    if any("(query)" in task for task in matched_tasks):
        return FirstLayerDMM(prompt=prompt)
    else:
        return matched_tasks

if __name__ == "__main__":
    while True:
        user_input = input(">>> ")
        output = FirstLayerDMM(user_input)
        print(output)
