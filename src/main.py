from src.voz.escuchar import escuchar
from src.core.comandos import procesar_comando
from src.voz.hablar import hablar

def main():
    hablar("Asistente iniciado")

    while True:
        comando = escuchar()
        procesar_comando(comando)

if __name__ == "__main__":
    main()

while True:
    comando = escuchar()

    if comando != "":
        procesar_comando(comando)