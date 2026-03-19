import speech_recognition as sr
import pyttsx3
import requests
import pytesseract
from PIL import Image, ImageGrab
import json
import tkinter as tk
from dotenv import dotenv_values

env_vars = dotenv_values(".env")
GroqAPIKey = env_vars.get("GroqAPIKey")

# Tesseract setup
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Voice engine setup
engine = pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Listen for voice
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I couldn't understand.")
        return ""
    except sr.RequestError:
        speak("Speech service is unavailable.")
        return ""

# Use Groq API
def get_ai_response(prompt):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GroqAPIKey}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "llama3-70b-8192",
        "messages": [{"role": "user", "content": prompt}]
    }
    try:
        response = requests.post(url, headers=headers, data=json.dumps(data))
        if response.status_code == 200:
            return response.json()["choices"][0]["message"]["content"].strip()
        else:
            return f"Error {response.status_code}: {response.text}"
    except Exception as e:
        return f"Request failed: {str(e)}"

# Region selector class
class ScreenSelector:
    def __init__(self):
        self.root = tk.Tk()
        self.root.attributes("-fullscreen", True)
        self.root.attributes("-alpha", 0.3)
        self.canvas = tk.Canvas(self.root, cursor="cross", bg='black')
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.start_x = self.start_y = None
        self.rect = None
        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.selection = None

    def on_press(self, event):
        self.start_x = self.canvas.canvasx(event.x)
        self.start_y = self.canvas.canvasy(event.y)
        self.rect = self.canvas.create_rectangle(self.start_x, self.start_y, self.start_x, self.start_y, outline="red")

    def on_drag(self, event):
        curX, curY = (self.canvas.canvasx(event.x), self.canvas.canvasy(event.y))
        self.canvas.coords(self.rect, self.start_x, self.start_y, curX, curY)

    def on_release(self, event):
        end_x = self.canvas.canvasx(event.x)
        end_y = self.canvas.canvasy(event.y)
        self.selection = (min(self.start_x, end_x), min(self.start_y, end_y),
                          max(self.start_x, end_x), max(self.start_y, end_y))
        self.root.destroy()

    def get_selection(self):
        self.root.mainloop()
        return self.selection

# Function to grab text from selected area
def capture_selected_text():
    selector = ScreenSelector()
    region = selector.get_selection()
    if region:
        screenshot = ImageGrab.grab(bbox=region)
        screenshot.save("selected_region.png")
        text = pytesseract.image_to_string(screenshot)
        return text
    return ""

# Main loop
if __name__ == "__main__":
    speak("Voice Assistant Activated. Say 'capture' when ready.")
    while True:
        command = listen()

        if "exit" in command or "quit" in command:
            speak("Goodbye!")
            break

        if "capture" in command:
            speak("Okay, please select the region you want me to read.")
            text = capture_selected_text()
            if not text.strip():
                speak("No text found in the selection.")
                continue
            print("Captured Text:\n", text)
            speak("What should I do with this text?")
            action = listen()

            if "explain" in action:
                speak("Explaining the code.")
                result = get_ai_response(f"Explain this code:\n{text}")
            elif "optimize" in action:
                result = get_ai_response(f"Optimize this code:\n{text}")
            elif "edit" in action or "improve" in action:
                result = get_ai_response(f"Improve this code:\n{text}")
            elif action:
                result = get_ai_response(f"{action}:\n{text}")
            else:
                result = "No valid action given."

            print(result)
            speak("Here is the result.")
            speak(result)
        else:
            speak("Say 'capture' to begin or 'exit' to quit.")
