# Asistente de Voz con IA Local (Jan)

## Descripción

Este proyecto implementa un asistente de voz utilizando Python, reconocimiento de voz y un modelo de inteligencia artificial ejecutado localmente mediante Jan.

El sistema permite interactuar mediante comandos de voz, procesar lenguaje natural y generar respuestas habladas sin depender de servicios externos de pago.

## Características

* Entrada de voz mediante micrófono
* Conversión de voz a texto (Speech-to-Text)
* Respuesta por voz (Text-to-Speech)
* Integración con IA local (Jan)
* Memoria conversacional (contexto)
* Activación por palabra clave (wake word)
* Arquitectura modular y escalable

## Arquitectura del Sistema

Micrófono → Reconocimiento de voz → Procesamiento de comandos → IA local (Jan) → Respuesta por voz

## Tecnologías Utilizadas

* Python 3.11
* SpeechRecognition
* PyAudio
* pyttsx3
* Requests
* Jan (modelo de lenguaje local)

## Estructura del Proyecto

```
src/
│
├── main.py
├── voz/
│   ├── escuchar.py
│   └── hablar.py
│
├── core/
│   ├── comandos.py
│   └── ia.py
│
└── config/
```

## Instalación

1. Instalar Python 3.11
2. Crear entorno virtual:

```
python -m venv asistente_voz
```

3. Activar entorno:

```
asistente_voz\Scripts\activate
```

4. Instalar dependencias:

```
pip install -r requirements.txt
```

## Ejecución

```
python -m src.main
```

## Uso

1. Activar el asistente diciendo:

```
hey asistente
```

2. Realizar preguntas o comandos, por ejemplo:

* "qué es una red"
* "qué es OSPF"
* "qué hora es"

3. Desactivar el asistente:

```
duerme
```

## Requisitos Adicionales

* Tener instalado Jan en el sistema
* Descargar un modelo de lenguaje (por ejemplo: Llama o Jan 4B)
* Activar la API local en:

```
http://127.0.0.1:1337
```

## Posibles Mejoras

* Integración con Arduino (control de dispositivos físicos)
* Interfaz gráfica de usuario
* Mejora en detección de palabra clave
* Persistencia de memoria


