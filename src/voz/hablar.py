import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 150)

def hablar(texto):
    print("Asistente:", texto)
    engine.say(texto)
    engine.runAndWait()