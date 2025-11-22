# Usa una imagen base oficial de Python ligera
FROM python:3.11-slim

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /usr/src/app

# Copia los archivos de dependencia e instala las dependencias
# ESTO ES LO CRÍTICO: SOLO COPIAR EL ARCHIVO DE REQUISITOS
COPY requirements.txt ./ 
RUN pip install --no-cache-dir -r requirements.txt

# Copia el resto del código de la aplicación (incluyendo app.py)
COPY . .

# Expone el puerto que usa Flask
EXPOSE 5000

# Define la variable de entorno para que Flask se ejecute
ENV FLASK_APP=app.py

# Comando de inicio de la aplicación
CMD ["python", "app.py"]