# 🌍 AI Travel Itinerary Planner

Una aplicación web inteligente que genera itinerarios de viaje personalizados utilizando inteligencia artificial. Desarrollada con Streamlit y Azure OpenAI, permite a los usuarios obtener recomendaciones de viaje basadas en sus destinos e intereses específicos.

## 📋 Tabla de Contenido

- [Características](#-características)
- [Arquitectura](#-arquitectura)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Tecnologías](#-tecnologías)
- [Instalación](#-instalación)
- [Configuración](#-configuración)
- [Uso](#-uso)
- [Deployment](#-deployment)
- [API Reference](#-api-reference)
- [Logs y Monitoreo](#-logs-y-monitoreo)
- [Contribución](#-contribución)
- [Licencia](#-licencia)

## ✨ Características

- **Generación Inteligente de Itinerarios**: Utiliza Azure OpenAI GPT-4 para crear itinerarios personalizados
- **Interfaz Web Intuitiva**: Interface de usuario simple y atractiva desarrollada con Streamlit
- **Personalización Avanzada**: Permite especificar ciudad destino e intereses múltiples
- **Logging Completo**: Sistema de logs detallado para monitoreo y debugging
- **Manejo de Errores**: Excepciones personalizadas con información detallada
- **Containerización**: Completamente dockerizado para fácil deployment
- **Kubernetes Ready**: Configuración lista para deployment en Kubernetes
- **Múltiples Proveedores LLM**: Soporte para Azure OpenAI y Groq (configurable)
- **Stack ELK Completo**: Monitoreo avanzado con Elasticsearch, Logstash, Kibana y Filebeat
- **Observabilidad**: Dashboard de métricas y logs en tiempo real

## 🏗️ Arquitectura

```mermaid
graph TD
    A[Usuario] --> B[Streamlit Web App]
    B --> C[TravelPlanner Core]
    C --> D[Itinerary Chain]
    D --> E[Azure OpenAI / Groq LLM]
    C --> F[Logger System]
    C --> G[Custom Exception Handler]
    F --> H[Log Files]
    
    subgraph "Monitoring Stack (ELK)"
        I[Filebeat] --> J[Logstash]
        J --> K[Elasticsearch]
        K --> L[Kibana Dashboard]
    end
    
    subgraph "External Services"
        E
    end
    
    subgraph "Core Components"
        C
        D
        F
        G
    end
    
    H -.-> I
```

### Flujo de Datos

1. **Input del Usuario**: Ciudad destino e intereses a través de la interfaz web
2. **Procesamiento**: La clase `TravelPlanner` procesa y valida los datos
3. **Generación**: El `itinerary_chain` utiliza el LLM para generar el itinerario
4. **Output**: Resultados mostrados en formato markdown en la interfaz web
5. **Logging**: Todas las operaciones se registran para monitoreo

## 📁 Estructura del Proyecto

```
AI-TRAVEL-ITINEARY-PLANNER/
├── 📱 app.py                          # Aplicación principal Streamlit
├── 🐳 Dockerfile                      # Configuración Docker
├── 📊 README.md                       # Documentación del proyecto
├── 📋 requirements.txt                # Dependencias Python
├── 🔧 setup.py                       # Configuración del paquete
├── 🌍 .env                           # Variables de entorno
├── 📁 src/                           # Código fuente principal
│   ├── 🧠 core/
│   │   └── planner.py                # Lógica principal del planificador
│   ├── 🔗 chains/
│   │   └── itinerary_chain.py        # Chain LangChain para generación
│   ├── ⚙️ config/
│   │   └── config.py                 # Configuración y variables
│   └── 🛠️ utils/
│       ├── logger.py                 # Sistema de logging
│       └── custom_exception.py       # Excepciones personalizadas
├── 📁 logs/                          # Archivos de log (generado)
├── 📁 AI_TRAVEL_ITINEARY_PLANNER.egg-info/ # Metadata del paquete
└── 📁 kubernetes/                    # Configuraciones K8s
    ├── ⚙️ k8s-deployment.yaml        # Deployment aplicación principal
    ├── 🔍 elasticsearch.yaml         # Configuración Elasticsearch
    ├── 📊 kibana.yaml                # Dashboard Kibana
    ├── 🔄 logstash.yaml              # Procesamiento de logs
    └── 📤 filebeat.yaml              # Recolección de logs
```

## 🛠️ Tecnologías

### Backend & Core
- **Python 3.10+**: Lenguaje de programación principal
- **LangChain**: Framework para aplicaciones LLM
- **Azure OpenAI**: Servicio de IA para generación de texto
- **Groq**: Proveedor alternativo de LLM (opcional)

### Frontend & UI
- **Streamlit**: Framework web para aplicaciones de datos
- **Markdown**: Renderizado de itinerarios

### DevOps & Deployment
- **Docker**: Containerización
- **Kubernetes**: Orquestación de contenedores
- **UV**: Gestor de dependencias Python moderno

### Logging & Monitoring
- **Python Logging**: Sistema de logs nativo
- **Custom Exception Handling**: Manejo avanzado de errores
- **Elasticsearch**: Motor de búsqueda y análisis de logs
- **Logstash**: Procesamiento y transformación de logs
- **Kibana**: Dashboard y visualización de datos
- **Filebeat**: Recolección y envío de logs

## 🚀 Instalación

### Prerequisitos

- Python 3.10 o superior
- UV package manager (recomendado) o pip
- Cuenta de Azure OpenAI o Groq API
- Docker (para containerización)
- Kubernetes (para deployment en cluster)

### Instalación Local

```bash
# Clonar el repositorio
git clone <repository-url>
cd AI-TRAVEL-ITINEARY-PLANNER

# Crear entorno virtual e instalar dependencias (UV)
uv venv
uv pip install -e .

# O usando pip tradicional
pip install -e .
```

### Instalación con Docker

```bash
# Construir imagen Docker
docker build -t streamlit-app:latest .

# Ejecutar contenedor
docker run -p 8501:8501 --env-file .env streamlit-app:latest
```

## ⚙️ Configuración

### Variables de Entorno

Crear archivo `.env` en el directorio raíz:

```env
# Azure OpenAI (Recomendado)
AZURE_OPENAI_API_KEY=tu_api_key_aqui
AZURE_OPENAI_ENDPOINT=https://tu-recurso.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT_NAME=tu_deployment_name

# Groq (Alternativo)
GROQ_API_KEY=tu_groq_api_key_aqui

# Opcional: Otros servicios
HUGGINGFACEHUB_API_TOKEN=tu_hf_token
HF_TOKEN=tu_hf_token
```

### Configuración del Modelo

El archivo `src/chains/itinerary_chain.py` permite configurar:
- **Modelo**: Cambiar entre Azure OpenAI y Groq
- **Temperatura**: Controlar creatividad (0.0-1.0)
- **Prompt Template**: Personalizar instrucciones del sistema

## 🎯 Uso

### Ejecutar la Aplicación

```bash
# Con UV
uv run streamlit run app.py

# Con Python tradicional
streamlit run app.py
```

### Interfaz Web

1. **Acceder**: Abrir `http://localhost:8501` en tu navegador
2. **Ciudad**: Introducir destino de viaje (ej: "París")
3. **Intereses**: Especificar intereses separados por comas (ej: "arte, museos, gastronomía")
4. **Generar**: Hacer click en "Generar itinerario"

### Ejemplos de Uso

```python
# Uso programático
from src.core.planner import TravelPlanner

planner = TravelPlanner()
planner.set_city("Barcelona")
planner.set_interests("arquitectura, playa, tapas")
itinerary = planner.create_itineary()
print(itinerary)
```

## 🚢 Deployment

### Docker Deployment

```bash
# Build
docker build -t travel-planner:latest .

# Run
docker run -d -p 8501:8501 \
  --env-file .env \
  --name travel-planner \
  travel-planner:latest
```

### Kubernetes Deployment

#### Aplicación Principal
```bash
# Crear secrets para variables de entorno
kubectl create secret generic llmops-secrets \
  --from-env-file=.env

# Aplicar deployment de la aplicación
kubectl apply -f k8s-deployment.yaml

# Verificar status
kubectl get pods,services
```

#### Stack ELK para Monitoreo
```bash
# Crear namespace para logging
kubectl create namespace logging

# Aplicar stack ELK en orden
kubectl apply -f elasticsearch.yaml
kubectl apply -f logstash.yaml
kubectl apply -f kibana.yaml
kubectl apply -f filebeat.yaml

# Verificar despliegue
kubectl get all -n logging
```

### Acceso a Servicios

```bash
# Aplicación Principal
# Para Minikube
minikube tunnel

# Para clusters cloud
kubectl get services streamlit-service

# Kibana Dashboard
# Acceso directo via NodePort
kubectl get services kibana -n logging
# URL: http://NODE_IP:30601

# Elasticsearch API
kubectl port-forward -n logging svc/elasticsearch 9200:9200
# URL: http://localhost:9200
```

## 📡 API Reference

### TravelPlanner Class

```python
class TravelPlanner:
    def __init__(self) -> None
    def set_city(self, city: str) -> None
    def set_interests(self, interests_str: str) -> None  
    def create_itineary(self) -> str
```

### Métodos Principales

#### `set_city(city: str)`
- **Descripción**: Establece la ciudad destino
- **Parámetros**: `city` - Nombre de la ciudad
- **Excepciones**: `CustomException` si hay error

#### `set_interests(interests_str: str)`
- **Descripción**: Procesa intereses del usuario
- **Parámetros**: `interests_str` - Intereses separados por comas
- **Excepciones**: `CustomException` si hay error

#### `create_itineary() -> str`
- **Descripción**: Genera itinerario usando IA
- **Retorna**: Itinerario en formato markdown
- **Excepciones**: `CustomException` si falla la generación

## 📊 Logs y Monitoreo

### Sistema de Logs Local

- **Ubicación**: `logs/log_YYYY-MM-DD.log`
- **Formato**: `%(asctime)s - %(levelname)s - %(message)s`
- **Niveles**: INFO, WARNING, ERROR

### Stack ELK para Monitoreo Avanzado

#### Elasticsearch
- **Puerto**: 9200
- **Función**: Almacenamiento e indexación de logs
- **Índices**: `filebeat-YYYY.MM.dd`

#### Logstash
- **Puerto**: 5044 (entrada Beats)
- **Función**: Procesamiento y transformación de logs
- **Pipeline**: Input → Filter → Output

#### Kibana
- **Puerto**: 30601 (NodePort)
- **Función**: Visualización y dashboard
- **URL**: `http://NODE_IP:30601`

#### Filebeat
- **Función**: Recolección de logs de contenedores
- **Fuente**: `/var/log/containers/*.log`
- **Destino**: Logstash

### Eventos Registrados

- Inicialización de componentes
- Configuración de ciudad e intereses
- Generación de itinerarios
- Errores y excepciones
- Métricas de uso y rendimiento

### Dashboards Disponibles

```bash
# Acceder a Kibana
http://NODE_IP:30601

# Crear índex pattern
filebeat-*

# Dashboards recomendados:
- Application Logs
- Error Tracking
- Performance Metrics
- User Activity
```

### Monitoreo de Errores

```python
# Las excepciones incluyen información detallada
CustomException("No se pudo generar el itinerario | Error: Connection error. | File: /path/to/file.py | Line: 63")
```

## 🤝 Contribución

### Desarrollo Local

```bash
# Instalar en modo desarrollo
uv pip install -e ".[dev]"

# Ejecutar tests (si están disponibles)
pytest

# Linting y formato
black src/
flake8 src/
```

### Guidelines

1. **Commits**: Usar conventional commits (`feat:`, `fix:`, `docs:`)
2. **Testing**: Agregar tests para nuevas funcionalidades
3. **Documentation**: Actualizar README y docstrings
4. **Error Handling**: Usar `CustomException` para errores específicos

## 📄 Licencia

Este proyecto está licenciado bajo [MIT License](LICENSE).

## 🙏 Agradecimientos

- **LangChain**: Framework LLM
- **Streamlit**: Framework web
- **Azure OpenAI**: Servicios de IA
- **Groq**: Servicios LLM alternativos

---

**Desarrollado por**: rsanchez  
**Versión**: 0.1  
**Última Actualización**: 2024

Para más información, consulta la documentación de cada componente en los archivos fuente correspondientes.