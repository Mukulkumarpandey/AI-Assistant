🎙️ Voice Assistant using Python & Deep Learning

This is a Python-based AI Voice Assistant that can listen to user commands, respond using Text-to-Speech, open applications/websites, play music, tell schedules, check system status, and answer basic questions using a trained deep learning chatbot model.

🚀 Features

🎤 Voice input using Speech Recognition

🔊 Voice output using Text-to-Speech (pyttsx3)

🌐 Open social media & websites (YouTube, WhatsApp, GitHub, etc.)

🖥️ Open system applications (Calculator, Notepad, CMD, Paint, etc.)

🤖 AI Chatbot using TensorFlow/Keras

📅 Tells today’s schedule

🔋 System status (CPU usage & Battery level)

🎶 Play random music from local system

👋 Smart greetings based on time & day

🧠 Technologies Used

Python

TensorFlow / Keras

SpeechRecognition

pyttsx3

NumPy

psutil

pyautogui

JSON & Pickle

Webbrowser

📁 Project Structure
├── main.py
├── chat_model.h5
├── tokenizer.pkl
├── label_encoder.pkl
├── intents.json
└── README.md

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/voice-assistant.git
cd voice-assistant

2️⃣ Install Required Libraries
pip install pyttsx3 SpeechRecognition numpy psutil pyautogui tensorflow


⚠️ Make sure microphone access is enabled.

▶️ How to Run
python main.py


Once started, the assistant will:

Greet you

Start listening for voice commands 🎧

🗣️ Example Voice Commands

“Open YouTube”

“Open Calculator”

“Play music”

“What is the system status”

“What is today’s schedule”

“Increase volume”

“Who are you”

“Exit”

🤖 AI Chatbot Working

Uses a trained TensorFlow model (chat_model.h5)

User voice → text → tokenized → padded → model prediction

Response selected from intents.json

🔐 Requirements

Windows OS (paths are Windows-based)

Microphone

Python 3.8+

🛠️ Future Improvements

Add weather updates 🌦️

Add email & WhatsApp automation 📩

GUI using Tkinter / PyQt

Cross-platform support

🙌 Author

Mukul Pandey
AI & Python Enthusiast 🚀