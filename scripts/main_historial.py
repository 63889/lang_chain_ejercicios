import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

# Configurar la API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Crear el modelo con memoria (chat)
modelo = genai.GenerativeModel("gemini-2.5-flash")
chat = modelo.start_chat(history=[])

# Bucle interactivo
print("Chat con Gemini (escribe 'salir' para terminar)\n")

while True:
    user_input = input("Tú: ")
    if user_input.lower() in ['salir', 'exit']:
        break

    respuesta = chat.send_message(user_input)
    print("Gemini:", respuesta.text)
