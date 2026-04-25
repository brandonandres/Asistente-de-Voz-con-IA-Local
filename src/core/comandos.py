import datetime
import os
from src.voz.hablar import hablar
from src.core.ia import consultar_ia

def procesar_comando(comando):

    if "hola" in comando:
        hablar("Hola Brandon, listo para ayudarte")
    
    elif "hora" in comando:
        hora = datetime.datetime.now().strftime("%H:%M")
        hablar(f"La hora es {hora}")

    elif "enciende luz" in comando:
        hablar("Encendiendo luz")
        print(">>> SIMULACIÓN: LED ON")

    elif "apaga luz" in comando:
        hablar("Apagando luz")
        print(">>> SIMULACIÓN: LED OFF")

    elif "abre google" in comando:
        hablar("Abriendo Google")
        os.system("start chrome https://www.google.com")

    elif "salir" in comando:
        hablar("Apagando sistema")
        exit()

    elif "como estas" in comando or "cómo estás" in comando:
        hablar("Estoy funcionando correctamente, gracias por preguntar")

    elif comando != "":
        respuesta = consultar_ia(comando)
        hablar(respuesta)