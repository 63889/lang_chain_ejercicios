# from openai import OpenAI
# from dotenv import load_dotenv
# import os

# load_dotenv()

# client = OpenAI(api_key=os.getenv("OPEANAI_API_KEY"))

# response = client.responses.create(
#     model="gpt-5",
#     input="Write a one-sentence bedtime story about a unicorn."
# )

# print(response.output_text)

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

cliente = Groq(api_key=os.getenv("GROQ_API_KEY"))

chat_completion = cliente.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content":"En qué consiste la prueba de Turing para diferir entre un humano y una máquina",
        }
    ],
    model="llama-3.3-70b-versatile",
)

print(chat_completion.choices[0].message.content)