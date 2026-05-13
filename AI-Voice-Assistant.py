import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import pyjokes
import threading
import tkinter as tk

# ---------------------------------------
# TEXT-TO-SPEECH (Fix: initialize ONCE)
# ---------------------------------------
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print(f"Assistant: {text}")
    try:
        engine.say(text)
        engine.runAndWait() 
    except Exception as e:
        print("Speech error:", e)

# ---------------------------------------
# GREETING
# ---------------------------------------

def wish_user():
    hour = int(datetime.datetime.now().hour)
    
    greeting = ""
    if hour < 12:
        greeting = "Good Morning!"
    elif hour < 18:
        greeting = "Good Afternoon!"
    else:
        greeting = "Good Evening!"
        
    full_message = f"{greeting} I am your voice assistant. How can I help you today?"
    speak(full_message)

# ---------------------------------------
# VOICE INPUT (Fixed Exception Handling)
# ---------------------------------------
def take_voice_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.pause_threshold = 1
        recognizer.energy_threshold = 300  # Fix: Makes recognition stable

        try:
            print("Listening...")
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)

            print("Recognizing...")
            query = recognizer.recognize_google(audio, language="en-in")
            print(f"You said: {query}")
            return query.lower()

        except (sr.WaitTimeoutError,  sr.UnknownValueError):
            speak("I didn't hear anything. Please try again.")
            return ""

        except Exception as e:
            specific_error_message = f"An unexpected error occurred: {e}"
            speak(specific_error_message)
            print("Error:", e)
            return ""

# ---------------------------------------
# MAIN ASSISTANT LOOP
# ---------------------------------------
stop_flag = False

def run_assistant():
    global stop_flag
    stop_flag = False

    wish_user()

    while not stop_flag:
        query = take_voice_command()
        if query == "":
            continue

        # Commands
        if "wikipedia" in query:
            speak("Searching Wikipedia...")
            topic = query.replace("wikipedia", "")
            try:
                result = wikipedia.summary(topic, sentences=2)
                speak("According to Wikipedia:")
                speak(result)
            except:
                speak("Sorry, I couldn't find information.")

        elif "open youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com/")

        elif "open google" in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com/")

        elif "time" in query:
            timeNow = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The current time is {timeNow}")

        elif "joke" in query:
            speak(pyjokes.get_joke())

        elif "stop" in query or "exit" in query or "bye" in query:
            speak("Goodbye! Have a great day!")
            break

        else:
            speak("I didn't understand. Can you say that again?")

    stop_flag = False

# ---------------------------------------
# TKINTER GUI
# ---------------------------------------
def start_assistant():
    threading.Thread(target=run_assistant, daemon=True).start()

def stop_assistant():
    global stop_flag
    stop_flag = True
    speak("Stopping the assistant.")

window = tk.Tk()
window.title("Voice Assistant")
window.geometry("300x200")

tk.Label(window, text="Voice Assistant", font=("Arial", 18)).pack(pady=20)

tk.Button(window, text="Start Listening", command=start_assistant,
          font=("Arial", 14)).pack(pady=10)

tk.Button(window, text="Stop", command=stop_assistant,
          font=("Arial", 14)).pack(pady=10)

window.mainloop()
