import speech_recognition as sr
import webbrowser
import pyttsx3

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(command):
    print("Command:", command)

    if "open google" in command.lower():
        speak("Opening Google")
        webbrowser.open("https://google.com")
    elif "open github" in command.lower():
        speak ("opening facebbok") 
        webbrowser.open("http://github.com")
    elif "open youtube" in command.lower(): 
        speak("opening youtube") 
        webbrowser.open("http://youtube.com") 
    elif "open gmail" in command.lower(): 
        speak("opeaning gamil.com") 
        webbrowser.open("http://gmail.com")
    elif "play" in command.lower(): 
        speak("your song") 
        webbrowser.open("https://www.youtube.com/watch?v=UU2PJLmqFGA&list=RDUU2PJLmqFGA&start_radio=1&pp=ygUFbWlyYWmgBwE%3D")


if __name__ == "__main__":
    speak("Initializing Jarvis")

    r = sr.Recognizer()

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = r.listen(source, timeout=3, phrase_time_limit=2)

            word = r.recognize_google(audio)

            if "jarvis" in word.lower():
                speak("Yes") and print("Yes") 

                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)

                command = r.recognize_google(audio)
                processCommand(command)

        except Exception as e:
            print("Error:", e)