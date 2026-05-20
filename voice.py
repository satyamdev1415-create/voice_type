import speech_recognition as sr
from datetime import datetime
import pyttsx3
import webbrowser
import os
import subprocess
import random
import json

engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio, language="en-in")
        print("You:", command)
        return command.lower()
    except:
        return ""


def open_website(name, url):
    speak(f"Opening {name}")
    webbrowser.open(url)


def calculate(command):
    try:
        command = command.replace("plus", "+")
        command = command.replace("minus", "-")
        command = command.replace("multiply", "*")
        command = command.replace("divide", "/")
        result = eval(command)
        speak(f"The result is {result}")
    except:
        speak("Sorry, I cannot calculate that.")

def save_note(note):
    with open("notes.txt", "a") as f:
        f.write(note + "\n")
    speak("Note saved successfully.")

def read_notes():
    try:
        with open("notes.txt", "r") as f:
            data = f.read()
            speak("Your notes are:")
            speak(data)
    except:
        speak("No notes found.")


def run_assistant():
    speak("Hello Satyam. I am ready.")

    while True:
        command = listen()

        if command == "":
            continue

        
        if "hello" in command:
            speak("Hello Satyam")

        elif "how are you" in command:
            speak("I am doing great.")

        elif "your name" in command:
            speak("I am your personal assistant.")

        elif "joke" in command:
            jokes = [
                "Why do programmers hate nature? Too many bugs.",
                "I told my computer I need a break. It said no problem, I will go to sleep."
            ]
            speak(random.choice(jokes))

    
        elif "time" in command:
            current_time = datetime.now().strftime("%I:%M %p")
            speak(f"The time is {current_time}")

        elif "date" in command:
            today = datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {today}")

        
        elif "youtube" in command:
            open_website("YouTube", "https://youtube.com")

        elif "google" in command:
            open_website("Google", "https://google.com")

        elif "instagram" in command:
            open_website("Instagram", "https://instagram.com")
            

        elif "github" in command:
            open_website("GitHub", "https://github.com")

        
        elif "search" in command:
            speak("What should I search?")
            query = listen()
            webbrowser.open(f"https://www.google.com/search?q={query}")
            speak(f"Here are results for {query}")

        
        elif "play song" in command:
            speak("Tell me song name")
            song = listen()
            webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
            speak(f"Playing {song}")

        
        elif "open notepad" in command:
            os.system("notepad")

        elif "open calculator" in command:
            os.system("calc")

        elif "shutdown" in command:
            speak("Shutting down in 5 seconds")
            os.system("shutdown /s /t 5")

        elif "restart" in command:
            os.system("shutdown /r /t 5")

        
        elif "screenshot" in command:
            os.system("powershell -command \"Add-Type -AssemblyName System.Windows.Forms; Add-Type -AssemblyName System.Drawing; $bmp = New-Object System.Drawing.Bitmap([System.Windows.Forms.Screen]::PrimaryScreen.Bounds.Width, [System.Windows.Forms.Screen]::PrimaryScreen.Bounds.Height); $graphics = [System.Drawing.Graphics]::FromImage($bmp); $graphics.CopyFromScreen(0,0,0,0,$bmp.Size); $bmp.Save('screenshot.png');\"")
            speak("Screenshot taken.")

        
        elif "roll dice" in command:
            speak(f"You got {random.randint(1,6)}")

        elif "toss coin" in command:
            speak(random.choice(["Heads", "Tails"]))

        elif "random number" in command:
            speak(f"Random number is {random.randint(1,100)}")

        elif "generate password" in command:
            chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
            password = "".join(random.choice(chars) for _ in range(10))
            speak(f"Your password is {password}")

        
        elif "take note" in command:
            speak("What should I write?")
            note = listen()
            save_note(note)

        elif "read note" in command:
            read_notes()

        
        elif "calculate" in command:
            speak("Tell me expression")
            exp = listen()
            calculate(exp)

        
        elif "guess game" in command:
            number = random.randint(1,10)
            speak("Guess a number between 1 to 10")
            guess = int(listen())
            if guess == number:
                speak("Correct!")
            else:
                speak(f"Wrong. Number was {number}")

        
        elif "exit" in command or "bye" in command:
            speak("Goodbye Satyam")
            break

        else:
            speak("I did not understand.")

run_assistant()