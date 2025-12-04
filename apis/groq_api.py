import json
import os 
from dotenv import load_dotenv
from groq import Groq

#modulos para el uso de langchain
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.memory import ConversationBufferMemory
# from langchain_community.memory import ConversationBufferMemory
# from langchain_community.chat_message_histories import ChatMessageHistory
#from langchain_core.memory import BaseMemory


#librerias para el ejercicio no.8
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.runnables import RunnablePassthrough

class GroqAPI:
    def __init__(self):
        load_dotenv()
        os.environ['GROQ_API_KEY'] = os.getenv('GROQ_API_KEY')
        self.cliente = Groq()
        self.modelo = "llama-3.3-70b-versatile"

        self.llm = ChatGroq(
            model=self.modelo,
            temperature=0.7
        )

        self.n_prompt = 0
        self.mensajes = []
        self.historial = []
        self.respuesta = ""

        #buffer de memoria (ejercicio 6)
        self.memoria = ConversationBufferMemory(return_messages=True)

        #buffer de memoria (ejercicio 7)
        self.memoria2 = ConversationBufferMemory(return_messages=True)

        #Archivo de tipo JSON (ejercicio 7)
        self.archivo_memoria = "memoria.json"

    def chatTemplate(self):
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", "{contexto}"),
            ("human", "{tema}")
        ])
    
    def langchain_simple(self, contexto, tema):
        self.chatTemplate()
        chain = self.prompt | self.llm
        self.respuesta = chain.invoke({"contexto": contexto , "tema": tema}).content
    
    def langchain_2(self, prompt, solicitud):
        prompt_resumen = PromptTemplate.from_template("{input}")
        prompt_traduccion = PromptTemplate.from_template("{solicitud}: {input}")

        chain_resumen = prompt_resumen | self.llm
        
        chain_traduccion = prompt_traduccion | self.llm

        # chain_final = chain_resumen | chain_traduccion

        chain_final = (
              chain_resumen 
            | StrOutputParser()
            | {"input": lambda x: x, "solicitud": lambda x: solicitud}
            | chain_traduccion
        )

        resultado = chain_final.invoke({"input":prompt, "solicitud":solicitud})
        texto_final = resultado.content if hasattr(resultado, "content") else str(resultado)

        self.respuesta = texto_final

        #print(f"El resultado obtenido fue: \'{texto_final}\'")

        #self.respuesta = texto_final.strip()

    def langchain_3(self, input, solicitud):
        prompt_resumen = PromptTemplate.from_template("{input}")
        prompt_traduccion = PromptTemplate.from_template("{solicitud}: {input}")

        #Encadenamiento moderno sin LLMChain
        chain = (
              prompt_resumen 
            | self.llm 
            | StrOutputParser()
            | {"input": lambda x: x, "solicitud": lambda x: solicitud}
            | prompt_traduccion
            | self.llm
        )
        
        resultado = chain.invoke({"input":input, "solicitud":solicitud})
        texto_final = resultado.content if hasattr(resultado, "content") else str(resultado)

        self.respuesta = texto_final
    
    def langchain_4(self, instrucciones, input):
        prompt = PromptTemplate.from_template("Generame {instrucciones} a partir de lo siguiente:\n\n{input}")

        chain = prompt | self.llm | StrOutputParser()

        resultado = chain.invoke({"instrucciones": instrucciones, "input":input})

        self.respuesta = resultado
    
    def langchain_5(self, instrucciones):
        contexto = PromptTemplate.from_template("Contexto: {contexto}")
        instruccion1 = PromptTemplate.from_template("{instruccion1}: {input}")
        instruccion2 = PromptTemplate.from_template("{instruccion2}: {input}")

        #Cadena
        chain = (
            contexto
            | self.llm
            | StrOutputParser()
            | {"input": lambda x: x , "instruccion1": lambda x: instrucciones["instruccion1"]}
            | instruccion1
            | self.llm
            | StrOutputParser()
            | {"input": lambda x: x , "instruccion2": lambda x: instrucciones["instruccion2"]}
            | instruccion2
            | self.llm
            | StrOutputParser()
        )

        resultado = chain.invoke({"contexto": instrucciones["contexto"], 
                                  "instruccion1":instrucciones["instruccion1"],
                                  "instruccion2":instrucciones["instruccion2"]})

        self.respuesta = resultado

    def langchain_6(self, input):
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", "Eres un asistente útil y recuerdas toda la conversación."),
            MessagesPlaceholder(variable_name="history"),  
            ("human", "{input}")
        ])

        historial = self.memoria.load_memory_variables({})["history"]

        chain = prompt | self.llm
        resultado = chain.invoke({"history": historial, "input": input}).content

        self.memoria.save_context({"input": input}, {"output": resultado})
        self.respuesta = resultado

    def langchain_7(self, input):
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", "Eres un asistente útil y recuerdas toda la conversación."),
            MessagesPlaceholder(variable_name="history"),  
            ("human", "{input}")
        ])

        self.cargar_memoria()

        historial = self.memoria2.load_memory_variables({}).get("history", [])
        chain = prompt | self.llm
        respuesta = chain.invoke({"history": historial, "input": input}).content
        self.memoria2.save_context({"input": input}, {"output": respuesta})
        self.guardar()
        self.respuesta = respuesta


    def langchain_8(self, pdf, pregunta):

        # 1. Cargar el documento
        loader = PyPDFLoader(pdf)
        paginas = loader.load()
        print(f"Documento cargado con {len(paginas)} páginas")

        # 2. Dividir el texto del documento
        spplitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        docs = spplitter.split_documents(paginas)
        print(f"Texto dividido en {len(docs)} fragmentos")

        # 3. Crear embeddings locales
        print("Generando embeddings locales con HuggingFace (esto puede tardar unos segundos la primera vez)...")
        embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

        # 4. Crear o cargar índice FAISS (para no recalcular embeddings cada vez)
        #INDEX_PATH = "faiss_local_index"
        INDEX_PATH = f"indices/{os.path.basename(pdf)[:-4]}_index"
        os.makedirs("indices", exist_ok=True)

        if os.path.exists(INDEX_PATH):
            print("Cargando índice FAISS existente...")
            vectorstore = FAISS.load_local(INDEX_PATH, embeddings, allow_dangerous_deserialization=True)
        else:
            print("Creando índice FAISS nuevo...")
            vectorstore = FAISS.from_documents(docs, embedding=embeddings)
            vectorstore.save_local(INDEX_PATH)

        retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

        # 5. Prompt
        template = """
            Usa el siguiente contexto para responder las preguntas del usuario.
            Si no hay suficiente información responde: "No tengo información suficiente."

            Contexto: {contexto}

            Pregunta: {pregunta}
        """

        prompt = ChatPromptTemplate.from_template(template)

        #6. Contruir el RAG Chain
        rag_chain = (
            {"contexto": retriever, "pregunta": RunnablePassthrough()}
            | prompt
            | self.llm
        )

        resultado = rag_chain.invoke(pregunta)
        self.respuesta = resultado.content
    
    # def procesar_documento(self):
    #     # 1. Cargar el documento
    #     loader = PyPDFLoader(self.ruta_documento)
    #     paginas = loader.load()
    #     print(f"Documento cargado con {len(paginas)} páginas")

    #     # 2. Dividir el texto del documento
    #     spplitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    #     docs = spplitter.split_documents(paginas)
    #     print(f"Texto dividido en {len(docs)} fragmentos")

    #     # 3. Crear embeddings locales
    #     print("Generando embeddings locales con HuggingFace (esto puede tardar unos segundos la primera vez)...")
    #     embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    #     # 4. Crear o cargar índice FAISS (para no recalcular embeddings cada vez)
    #     INDEX_PATH = "faiss_local_index"

    #     if os.path.exists(INDEX_PATH):
    #         print("Cargando índice FAISS existente...")
    #         vectorstore = FAISS.load_local(INDEX_PATH, embeddings, allow_dangerous_deserialization=True)
    #     else:
    #         print("Creando índice FAISS nuevo...")
    #         vectorstore = FAISS.from_documents(docs, embedding=embeddings)
    #         vectorstore.save_local(INDEX_PATH)

    #     retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    def guardar(self):
        """
        Extrae el prompt y la respuesta del chatbot a una lista y
        guarda la lista en un archivo de tipo JSON.
        """
        memoria = self.memoria2.load_memory_variables({})
        historial = []
        for mensaje in memoria.get("history", []):
            #Obtener el contenido de la memoria y añadirlo a una variable de tipo lista
            #en un formato de diccionario
            if hasattr(mensaje, "type") and hasattr(mensaje, "content"):
                historial.append({"type": mensaje.type, "content": mensaje.content})
        
        with open(self.archivo_memoria, "w", encoding="utf-8") as archivo:
            json.dump({"history": historial}, archivo, ensure_ascii=False, indent=2)
    
    def cargar_memoria(self):
        """
        Carga la memoria del chatbot de acuerdo al contenido de un archivo de tipo JSON.
        """
        if os.path.exists(self.archivo_memoria):
            #Asegurarse de que el archivo .JSON está disponible
            with open(self.archivo_memoria, "r", encoding="utf-8") as archivo:
                #Carga el archivo .JSON
                datos = json.load(archivo)
                #Itera sobre la lista de registros del archivo
                for i in datos.get("history", []):
                    #De acuerdo al tipo de mensaje, se carga en un contexto u otro
                    if i["type"] == "human":
                        self.memoria2.chat_memory.add_user_message(i["content"])
                    elif i["type"] == "ai":
                        self.memoria2.chat_memory.add_ai_message(i["content"])

    def pregunta(self, prompt):
        chat = self.cliente.chat.completions.create(
            messages=[
                {
                    "role":"user",
                    "content": f"${prompt}",
                }
            ], model=self.modelo
        )
        self.respuesta = chat.choices[0].message.content
    
    def historial_limitado(self, prompt):
        if(self.n_prompt >= 3 or prompt.upper() == "SALIR"):
            self.n_prompt = 0
            self.mensajes.clear()
            

        # Agregar mensaje del usuario al historial 
        self.mensajes.append({"role": "user", "content": prompt})

        #Generar respuesta
        chat = self.cliente.chat.completions.create(
            messages=self.mensajes,
            model=self.modelo,
            temperature=0.7,
            max_tokens=1024,
        )

        self.respuesta = chat.choices[0].message.content

        #Agregar respuesta del asistente al historial
        self.mensajes.append({"role": "assistant", "content": self.respuesta})

        self.n_prompt += 1
    
    def historial_ilimitado(self, prompt):
        self.historial.append({"role": "user", "content": prompt})

        #Generar respuesta
        chat = self.cliente.chat.completions.create(
            messages=self.historial,
            model=self.modelo,
            temperature=0.7,
            max_tokens=1024,
        )

        self.respuesta = chat.choices[0].message.content

        #Agregar respuesta del asistente al historial
        self.historial.append({"role": "assistant", "content": self.respuesta})
 
    
    def imprimir_respuesta(self):
        return self.respuesta
    

# t = GroqAPI()
# # t.pregunta("Cómo estás")
# # print(t.imprimir_respuesta())

# t.langchain_simple("Eres un político corupto qué está por iniciar su campaña", "La pobreza")
# print(t.imprimir_respuesta())