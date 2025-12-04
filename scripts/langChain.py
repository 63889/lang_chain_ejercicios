# #Instalar langChain
# #pip install -U langchain

# from langchain.agents import create_agent
# import os
# from dotenv import load_dotenv
# from groq import Groq
# load_dotenv()


# #cliente = Groq(api_key=os.getenv("GROQ_API_KEY"))
# modelo = "llama-3.3-70b-versatile"

# def get_weather(ciudad:str) -> str:
#     "Obtener el clima de una ciudad"
#     return f"It's always sunny in {ciudad}!"

# agent = create_agent(
    
#     api_key = os.getenv("GROQ_API_KEY"),
#     model = modelo,
#     tools=[get_weather],
#     system_prompt="You are a helpful assistant",
# )

# #Ejecutar el agente
# agent.invoke(
#     {"messages":[{"role":"user", "content":"what is the weather in sf"}]}
# )

import getpass
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

#Cargar las variables de entorno en el archivo .env
load_dotenv()

# Verificar la existencia de la variable de entorno GROQ_API_KEY,
# la cual se encuentra en el archivo .env,
# en caso de no encontrar la variable se mostrará un prompt esperando
# la entrada explícita del api key
if "GROQ_API_KEY" not in os.environ:
    os.environ["GROQ_API_KEY"] = getpass.getpass("Enter your Groq API key: ")

# Se inicializa el modelo con los parámetros modelo  y temperatura
# El apikey es tomada directamente de las variables de entorno
llm = ChatGroq(
    model="llama-3.3-70b-versatile",  
    temperature=0.7,         # Controla la creatividad (0 = determinista, 1 = más aleatoria)
)

# Invocar el modelo con un mensaje simple, en este caso: 
#Por qué el cielo es azúl en un solo enunciado
response = llm.invoke("Explain why the sky is blue in one sentence.")

# Se impríme el resultado
print(response.content)


