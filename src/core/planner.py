# Importamos los tipos de mensajes que representan la conversación
# HumanMessage = mensaje escrito por el usuario
# AIMessage = mensaje generado por la IA
from langchain_core.messages import HumanMessage, AIMessage

# Importamos la función que genera el itinerario usando el LLM
from src.chains.itinerary_chain import generate_itineary

# Importamos el logger para registrar información, advertencias y errores
from src.utils.logger import get_logger

# Importamos la clase de excepción personalizada para manejar errores específicos
from src.utils.custom_exception import CustomException


# Inicializamos el logger con el nombre de este módulo
logger = get_logger(__name__)


# Definimos la clase TravelPlanner (Planificador de Viajes)
class TravelPlanner:
    def __init__(self):
        # Historial de mensajes entre el usuario y la IA
        self.messages = []
        # Ciudad seleccionada por el usuario
        self.city = ""
        # Lista de intereses del usuario
        self.interests = []
        # Itinerario generado por la IA
        self.itineary = ""

        # Registramos en el log que se creó correctamente una instancia de TravelPlanner
        logger.info("Instancia de TravelPlanner inicializada")

    # Método para establecer la ciudad
    def set_city(self, city: str):
        try:
            self.city = city                                  # Guardamos la ciudad en la variable de la clase
            self.messages.append(HumanMessage(content=city))  # Registramos la ciudad como mensaje humano
            logger.info("Ciudad establecida correctamente")
        except Exception as e:
            logger.error(f"Error al establecer la ciudad: {e}")    # Registramos el error en el log
            raise CustomException("No se pudo establecer la ciudad", e)  # Lanzamos una excepción personalizada
        
    # Método para establecer los intereses (recibe un string con intereses separados por comas)
    def set_interests(self, interests_str: str):
        try:
            # Dividimos el string por comas y eliminamos espacios extra
            self.interests = [i.strip() for i in interests_str.split(",")]
            # Guardamos los intereses como mensaje humano en el historial
            self.messages.append(HumanMessage(content=interests_str))
            logger.info("Intereses establecidos correctamente")
        except Exception as e:
            logger.error(f"Error al establecer intereses: {e}")
            raise CustomException("No se pudieron establecer los intereses", e)
        
    # Método para crear un itinerario usando el modelo de IA
    def create_itineary(self):
        try:
            logger.info(f"Generando itinerario para {self.city} con intereses: {self.interests}")
            
            # Llamamos a la función que genera el itinerario con la ciudad e intereses
            itineary = generate_itineary(self.city, self.interests)

            # Guardamos el itinerario generado en la clase
            self.itineary = itineary

            # Registramos el itinerario en el historial como un mensaje de la IA
            self.messages.append(AIMessage(content=itineary))

            logger.info("Itinerario generado correctamente")

            return itineary   # Devolvemos el itinerario generado
        except Exception as e:
            logger.error(f"Error al generar el itinerario: {e}")
            raise CustomException("No se pudo generar el itinerario", e)
