import requests

URL = "http://127.0.0.1:1337/v1/chat/completions"

# memoria de conversación
historial = [
    {"role": "system", "content": "Eres un asistente experto en redes y tecnología. Responde claro y breve."}
]

def consultar_ia(pregunta):
    try:
        historial.append({"role": "user", "content": pregunta})

        data = {
            "model": "Jan-v3.5-4B-Q4_K_XL",
            "messages": historial,
            "temperature": 0.7,
            "max_tokens": 200
        }

        response = requests.post(URL, json=data)

        if response.status_code == 200:
            resultado = response.json()
            respuesta = resultado["choices"][0]["message"]["content"]

            historial.append({"role": "assistant", "content": respuesta})

            return respuesta
        else:
            print("ERROR HTTP:", response.status_code, response.text)
            return "Error con la IA local"

    except Exception as e:
        print("ERROR IA LOCAL:", e)
        return "No pude conectar con Jan"