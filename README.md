# Nova - The Voice Assistant

Nova is an advanced, AI-powered desktop voice assistant built using Python and PyQt5. It features real-time search capabilities, automation, image generation, and conversational abilities using the latest state-of-the-art language models from Cohere and Groq.

## Features
- **Conversational Chatbot**: Employs advanced LLMs for human-like conversations.
- **Real-Time Search**: Can dynamically search the internet for up-to-date information.
- **Automation**: Execute commands like opening apps, playing media, and system controls.
- **Voice Interface**: Real-time speech-to-text and text-to-speech feedback.
- **GUI**: A fully interactive desktop graphical user interface with a real-time chat display.

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r Requirements.txt
   ```
2. **Setup Environment**:
   Create a `.env` file in the root directory and add the following keys:
   ```env
   CohereAPIKey=your_cohere_key
   Username=YourName
   Assistantname=Nova
   GroqAPIKey=your_groq_key
   InputLanguage=en
   AssistantVoice=en-US-AriaNeural
   HuggingFaceAPIKey=your_huggingface_key
   ```
3. **Run the Assistant**:
   ```bash
   python Main.py
   ```

## Requirements
- Chrome installed (for Selenium-based speech recognition)
- Internet connection for API and Real-Time Search operations.

## License
MIT License.
