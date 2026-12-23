
import speech_recognition as sr
import sounddevice as sd
import numpy as np
import pyttsx3
import webbrowser
import urllib.parse
import subprocess
from datetime import datetime

# -------------------------------
# 1. INITIALIZE JARVIS
# -------------------------------

engine = pyttsx3.init()
engine.setProperty("rate", 175)

def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()


# -------------------------------
# 2. LISTEN TO YOUR VOICE
# -------------------------------

def listen():
    recognizer = sr.Recognizer()

    try:
        print("\nListening... Speak now!")

        audio = sd.rec(
            int(5 * 16000),
            samplerate=16000,
            channels=1,
            dtype="int16"
        )

        sd.wait()

        audio_bytes = audio.tobytes()

        audio_data = sr.AudioData(
            audio_bytes,
            16000,
            2
        )

        command = recognizer.recognize_google(audio_data)

        print("YOU:", command)
        return command.lower()

    except sr.UnknownValueError:
        print("Didn't understand. Try again.")
        return ""

    except sr.RequestError:
        speak("Internet connection problem.")
        return ""

    except Exception as e:
        print("Error:", e)
        return ""


# -------------------------------
# 3. OPEN WEBSITES
# -------------------------------

def youtube_search(song):
    query = urllib.parse.quote_plus(song)
    url = "https://www.youtube.com/results?search_query=" + query
    webbrowser.open(url)


def open_tradingview():
    webbrowser.open(
        "https://www.tradingview.com/chart/?symbol=RUUSD"
    )


# -------------------------------
# 4. HANDLE COMMANDS
# -------------------------------

def run_jarvis(command):

    if "tradingview" in command or "ruusd" in command:
        speak("Opening TradingView.")
        open_tradingview()

    elif "youtube" in command:
        speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")

    elif "calculator" in command:
        speak("Opening calculator.")
        subprocess.Popen("calc.exe")

    elif "notepad" in command:
        speak("Opening notepad.")
        subprocess.Popen("notepad.exe")

    elif "file explorer" in command or "files" in command:
        speak("Opening file explorer.")
        subprocess.Popen("explorer.exe")

    elif "tame impala loser" in command:
        speak("Searching for Tame Impala.")
        youtube_search("Tame Impala Loser song")

    elif "let it happen" in command:
        speak("Playing Let It Happen.")
        youtube_search("Tame Impala Let It Happen")

    elif "story of my life" in command:
        speak("Playing Story of My Life.")
        youtube_search("One Direction Story of My Life")

    elif "father said" in command or "avicii" in command:
        speak("Searching for Avicii.")
        youtube_search("Avicii The Nights live")

    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        speak("The time is " + current_time)

    elif "stop jarvis" in command or "exit" in command:
        speak("Goodbye. Shutting down.")
        return False

    else:
        speak("Sorry, I don't know that command yet.")

    return True


# -------------------------------
# 5. START JARVIS
# -------------------------------

speak("Hello! Jarvis is online.")

running = True

while running:
    command = listen()

    if command:
        running = run_jarvis(command)
