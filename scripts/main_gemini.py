import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

#Set yout API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
modelo = genai.GenerativeModel('gemini-flash-latest')
#respuesta = modelo.chat.completions.create(model=modelo, messages=[{"role": "user", "content": "Resume el libro del Principito en 5 líneas."}])
prompt = "Resume el libro del Principito en 5 líneas."
respuesta = modelo.generate_content(prompt)
print(respuesta.text)