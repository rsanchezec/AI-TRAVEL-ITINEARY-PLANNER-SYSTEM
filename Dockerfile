## Imagen base: Python 3.10 en versión ligera (slim)
FROM python:3.10-slim

## Variables de entorno esenciales
# PYTHONDONTWRITEBYTECODE=1 → evita que Python genere archivos .pyc
# PYTHONUNBUFFERED=1 → asegura que la salida de logs se muestre en tiempo real (sin buffer)
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

## Directorio de trabajo dentro del contenedor (todo se ejecutará dentro de /app)
WORKDIR /app

## Instalación de dependencias del sistema necesarias
##  build-essential  → Paquete básico de compilación (gcc, make, etc.)
##  curl  → Herramienta para hacer requests desde consola
##  curl  → Herramienta para hacer requests desde consola
##  rm -rf /var/lib/apt/lists/* → Limpieza para reducir tamaño de la imagen
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

## Copiar todo el contenido del proyecto local al contenedor
COPY . .

## Instalar dependencias del proyecto usando setup.py en modo editable
RUN pip install --no-cache-dir -e .

## Puerto expuesto por Streamlit (8501 por defecto)
EXPOSE 8501

## Comando por defecto al iniciar el contenedor
# Lanza la aplicación Streamlit (app.py) en el puerto 8501 accesible desde cualquier IP (0.0.0.0)
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0", "--server.headless=true"]
