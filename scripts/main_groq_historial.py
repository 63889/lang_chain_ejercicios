import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

modelo = "llama-3.3-70b-versatile"
mensajes = []

# Bucle interactivo
#print("Chat con Groq (escribe 'salir' para terminar)\n")

print(f"Groq [{modelo}]")
n_prompt = 0

while True:
    user_input = input("Tú: ")
    # if user_input.lower() in ['salir', 'exit']:
    #     break

    if n_prompt == 5: 
        n_prompt = 0
        mensajes.clear()


    # Agregar mensaje del usuario al historial
    mensajes.append({"role": "user", "content": user_input})

    # Generar respuesta
    chat_completion = client.chat.completions.create(
        messages=mensajes,
        model=modelo,
        temperature=0.7,  # Opcional: ajusta para más/creatividad (0-2)
        max_tokens=1024,  # Límite de tokens en la respuesta
    )

    respuesta = chat_completion.choices[0].message.content
    print("Groq:", respuesta)

    # Agregar respuesta al historial para memoria
    mensajes.append({"role": "assistant", "content": respuesta})
    n_prompt +=1

