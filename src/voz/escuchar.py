import speech_recognition as sr

def escuchar():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Escuchando...")
        r.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except sr.WaitTimeoutError:
            return ""

    try:
        comando = r.recognize_google(audio, language="es-CO")
        print("Usuario:", comando)
        return comando.lower()
    except:
        return ""