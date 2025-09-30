# Importamos la clase ChatGroq para conectarnos al LLM de Groq
#from langchain_groq import ChatGroq

# Importamos ChatPromptTemplate, que nos permite definir plantillas de prompts (instrucciones)
from langchain_core.prompts import ChatPromptTemplate

# Cliente de LangChain para usar modelos de Azure OpenAI (chat/completions).
from langchain_openai import AzureChatOpenAI

# Importamos la clave de la API desde nuestra configuración
#from src.config.config import GROQ_API_KEY
from src.config.config import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_DEPLOYMENT_NAME
)
azure_endpoint = AZURE_OPENAI_ENDPOINT
api_key = AZURE_OPENAI_API_KEY
deployment_name = AZURE_OPENAI_DEPLOYMENT_NAME

'''1
# Creamos una instancia del modelo LLM de Groq
llm = ChatGroq(
    groq_api_key = GROQ_API_KEY,          # Clave de autenticación para acceder al servicio de Groq
    model_name = "llama-3.3-70b-versatile", # Modelo específico de LLaMA 3.3 (70B) optimizado para múltiples tareas
    temperature = 0.3                     # Nivel de creatividad: 0.3 significa respuestas más enfocadas y menos aleatorias
)
'''
# Creamos una instancia del modelo LLM de OPENAI
llm = AzureChatOpenAI(
    azure_endpoint=azure_endpoint,      # URL base de tu recurso Azure OpenAI
    api_key=api_key,                    # Clave del recurso
    api_version="2024-05-01-preview",   # Versión de la API
    azure_deployment=deployment_name,   # Nombre del deployment (ej. "rsc-gpt-4o")
    temperature=0.3                     # 0 = respuestas más determinísticas
)

# Definimos una plantilla de prompt para generar itinerarios de viaje
itnineary_prompt = ChatPromptTemplate([
    # Mensaje del sistema: establece el rol del modelo como asistente de viajes
    ("system", "Eres un asistente de viajes útil. Crea un itinerario de un día para {city} "
               "basado en los intereses del usuario: {interests}. Proporciona un itinerario breve en viñetas."),
    
    # Mensaje del usuario: ejemplo de solicitud humana al modelo
    ("human", "Crea un itinerario para mi viaje de un día")
])


# Función que genera el itinerario
def generate_itineary(city: str, interests: list[str]) -> str:
    # Llamamos al modelo pasando los mensajes formateados con la ciudad e intereses del usuario
    response = llm.invoke(
        itnineary_prompt.format_messages(city=city, interests=', '.join(interests))
    )

    # Devolvemos el contenido de la respuesta generada por el modelo
    return response.content
