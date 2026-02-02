import sys
from xml.parsers.expat import model
import pyttsx3
import speech_recognition as sr
import datetime
import time
import webbrowser as wb
import pyautogui
import os
import json
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import random
import numpy as np
import psutil

with open('intents.json', 'r') as f:
    data = json.load(f)

model = load_model('chat_model.h5')

with open('tokenizer.pkl', 'rb') as f:
    tokenizer = pickle.load(f)

with open('label_encoder.pkl', 'rb') as encoder_file:
    label_encoder = pickle.load(encoder_file)




def initialie_engine():
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  # Set to female voice, male  voice is voices[0]
    rate = engine.getProperty('rate')
    engine.setProperty('rate', rate-50)
    volume = engine.getProperty('volume')
    engine.setProperty('volume', volume+0.25)
    return engine

def speak(text):
    engine = initialie_engine()
    engine.say(text)
    engine.runAndWait()

def command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening...", end="", flush=True)
        r.pause_threshold = 1
        r.phrase_threshold = 0.3
        r.sample_rate = 48000
        r.dynamic_energy_threshold = True
        r.operation_timeout = 5
        r.non_speaking_duration = 0.5
        r.dynamic_energy_adjustment = 2
        r.energy_threshold = 4000
        r.phrase_time_limit = 10
        audio = r.listen(source)

    try:
        print("\r", end="", flush=True)
        print("Recognizing...", end="", flush=True)
        query = r.recognize_google(audio, language='en-in')
        print("\r", end="", flush=True)
        print(f"User said: {query}\n")
    except Exception as e:
        print("Say that again please...")
        return "None"
    return query 

def cal_day():
    day = datetime.datetime.today().weekday() + 1
    day_dict = {1: 'Monday', 2: 'Tuesday',
                3: 'Wednesday', 4: 'Thursday',
                5: 'Friday', 6: 'Saturday',
                7: 'Sunday'}
    if day in day_dict.keys():
        day_of_the_week = day_dict[day]
        # speak(f"Today is {day_of_the_week}")
        # print(f"Today is {day_of_the_week}")
    return day_of_the_week

def wishMe():
    hour = int(datetime.datetime.now().hour)
    t = time.strftime("%I:%M %p")
    day = cal_day()
    
    if(hour >= 0) and (hour <= 12) and ('AM' in t):
        speak(f"Good Morning Mukul, Today is {day} and the time is {t}")
    elif(hour >= 12) and (hour <= 16) and ('PM' in t):
        speak(f"Good Afternoon Mukul, Today is {day} and the time is {t}")
    else:
        speak(f"Good Evening Mukul, Today is {day} and the time is {t}")

def social_media(command): # it will open some social media websites
    if 'Instagram' in command:
        speak("Opening Instagram")
        wb.open("https://www.instagram.com/")

    elif 'whatsapp' in command:
        speak("Opening your WhatsApp")
        wb.open("https://web.whatsapp.com/")

    elif 'youtube' in command:
        speak("Opening YouTube")
        wb.open("https://www.youtube.com/")

    elif 'facebook' in command:
        speak("Opening Facebook")
        wb.open("https://www.facebook.com/")

    elif 'chrome' in command:
        speak("Opening Google Chrome")
        wb.open("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")

    elif 'github' in command:
        speak("Opening GitHub")
        wb.open("https://www.github.com/")

    elif 'vscode' in command:
        speak("Opening your Visual Studio Code")
        wb.open("C:\\Users\\Mukul\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe")

    elif 'chatgpt' in command:
        speak("Opening Chat GPT")
        wb.open("https://chat.openai.com/")

def openApp(command):  # it will open some basic applications
    if 'calculator' in command:
        speak("Opening Calculator")
        os.startfile("C:\\Windows\\System32\\calc.exe")

    elif 'notepad' in command:
        speak("Opening Notepad")
        os.startfile("C:\\Windows\\System32\\notepad.exe")

    elif 'cmd' in command:
        speak("Opening Command Prompt")
        os.startfile("C:\\Windows\\System32\\cmd.exe")
    
    elif 'anaconda prompt' in command:
        speak("Opening Anaconda Prompt")
        os.startfile("C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\Anaconda (anaconda)\\Anaconda Prompt.lnk")
    
    elif 'control panel' in command:
        speak("Opening Control Panel")
        os.startfile("C:\\Windows\\System32\\control.exe")
    
    elif 'file explorer' in command:
        speak("Opening File Explorer")
        os.startfile("C:\\Windows\\explorer.exe")
    
    elif 'task manager' in command:
        speak("Opening Task Manager")
        os.startfile("C:\\Windows\\System32\\Taskmgr.exe")
    
    elif 'paint' in command:
        speak("Opening Paint")
        os.startfile("C:\\Windows\\System32\\mspaint.exe")


    
    
def schedule():
    day = cal_day().lower()
    speak(f"Fetching your today schedule is")
    week={
        "monday": "9 AM to 10 AM - Mathematics, 10 AM to 11 AM - Physics, 11 AM to 12 PM - Chemistry, 1 PM to 2 PM - Computer Science",
        "tuesday": "9 AM to 10 AM - English, 10 AM to 11 AM - History, 11 AM to 12 PM - Geography, 1 PM to 2 PM - Physical Education",
        "wednesday": "9 AM to 10 AM - Biology, 10 AM to 11 AM - Economics, 11 AM to 12 PM - Political Science, 1 PM to 2 PM - Art",
        "thursday": "9 AM to 10 AM - Mathematics, 10 AM to 11 AM - Physics, 11 AM to 12 PM - Chemistry, 1 PM to 2 PM - Computer Science",
        "friday": "9 AM to 10 AM - English, 10 AM to 11 AM - History, 11 AM to 12 PM - Geography, 1 PM to 2 PM - Physical Education",
        "saturday": "9 AM to 10 AM - Biology, 10 AM to 11 AM - Economics, 11 AM to 12 PM - Political Science, 1 PM to 2 PM - Art",
        "sunday": "It's Sunday, no classes today. Enjoy your day!"
    }
    if day in week.keys():
        speak(week[day])

def browsing(query):
    if 'google' in query:
        speak("sir, what should I search on google...")
        s = command().lower()
        wb.open(f"{s}")
    # elif 'brave' in query:
    #     speak("sir, what should I search on brave...")
    #     s = command().lower()
    #     wb.open(f"{s}")
    # elif 'edge' in query:
    #     speak("sir, what should I search on edge...")
    #     s = command().lower()
    #     wb.open(f"{s}")

def condition():
    usage = str(psutil.cpu_percent())
    speak(f"CPU is at {usage} percent")
    battery = psutil.sensors_battery()
    percantage = battery.percent
    speak(f"Battery is at {percantage} percent")

    if percantage >= 75:
        speak("We have enough battery to continue our work")
    elif percantage >= 40 and percantage < 75:
        speak("We should consider plugging in the charger soon")
    else:
        speak("Battery is low, please plug in the charger")


if __name__ == "__main__":
    wishMe()
    while True:
        query = command().lower()
        # query = input("Enter your command: ")
        if ('Instagram' in query) or ('whatsapp' in query) or ('youtube' in query) or ('facebook' in query) or ('chrome' in query) or ('github' in query) or ('vscode' in query) or ('chatgpt' in query):
            social_media(query)
        
        elif ('university time-table' in query) or ('scehdule' in query):
            schedule()
        
        elif ('volume up' in query) or ('increase volume' in query):
            pyautogui.press('volumeup')
            speak("Volume Increased")
        
        elif ('volume down' in query) or ('decrease volume' in query):
            pyautogui.press('volumedown')
            speak("Volume Decreased")
        
        elif ('mute volume' in query) or ('mute the sound' in query):
            pyautogui.press('volumemute')
            speak("Volume Muted")
        
        elif ('calculator' in query) or ('notepad' in query) or ('cmd' in query) or ('anaconda prompt' in query) or ('control panel' in query) or ('file explorer' in query) or ('task manager' in query) or ('paint' in query):
            openApp(query) 
        
        elif ('what' in query) or ('who' in query) or ('thanks' in query) or ('hi' in query) or ('how' in query):
            padded_sequences = pad_sequences(tokenizer.texts_to_sequences([query]), maxlen=20, truncating='post')
            result = model.predict(padded_sequences)
            tag = label_encoder.inverse_transform([np.argmax(result)])
    
            for i in data['intents']:
                if i['tag'] == tag:
                    speak(np.random.choice(i['responses']))
        
        elif ('google' in query) or ('brave' in query) or ('edge' in query):
            browsing(query)
        
        elif ('play music' in query) or ('play song' in query):
            music_dir = 'C:\\Users\\Mukul\\Music\\Favorite Songs'
            songs = os.listdir(music_dir)
            random_song = random.choice(songs)
            os.startfile(os.path.join(music_dir, random_song))
            speak("Playing Music")
        
        elif ('system condition' in query) or ('system status' in query) or ('battery status' in query):
            speak("Checking system condition")
            condition()
         
        elif 'exit' in query or 'quit' in query or 'stop' in query:
            sys.exit()

# speak("Hello, i am Mika,  how can I assist you today?") 