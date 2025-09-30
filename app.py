# Importamos Streamlit, librería para construir la interfaz web
import streamlit as st

# Importamos nuestra clase principal que gestiona la lógica del planificador
from src.core.planner import TravelPlanner

# Importamos dotenv para cargar variables de entorno (ej. claves API)
from dotenv import load_dotenv


# Configuración básica de la página en Streamlit
st.set_page_config(page_title="AI Travel Planner")

# Título de la aplicación
st.title("Planificador de Itinerarios con IA")

# Texto introductorio que aparece bajo el título
st.write("Planifica tu itinerario de viaje ingresando tu ciudad e intereses")


# Cargamos las variables de entorno desde el archivo .env
load_dotenv()


# Definimos un formulario en Streamlit para capturar datos del usuario
with st.form("planner_form"):
    # Campo de texto para que el usuario ingrese la ciudad
    city = st.text_input("Ingrese el nombre de la ciudad de su viaje")
    
    # Campo de texto para que el usuario ingrese intereses separados por comas
    interests = st.text_input("Ingrese sus intereses (separados por comas)")
    
    # Botón para enviar el formulario
    submitted = st.form_submit_button("Generar itinerario")

    # Si el usuario presiona el botón "Generar itinerario"
    if submitted:
        # Validamos que se haya ingresado ciudad e intereses
        if city and interests:
            # Creamos una instancia del planificador
            planner = TravelPlanner()
            
            # Guardamos la ciudad en el planificador
            planner.set_city(city)
            
            # Guardamos los intereses en el planificador
            planner.set_interests(interests)
            
            # Generamos el itinerario usando la IA
            itineary = planner.create_itineary()

            # Mostramos el itinerario en pantalla
            st.subheader("📄 Tu Itinerario")
            st.markdown(itineary)
        else:
            # Si falta información, mostramos una advertencia
            st.warning("Por favor, ingrese una Ciudad y al menos un Interés para continuar")
