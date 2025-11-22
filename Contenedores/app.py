import time
import socket
import redis
from flask import Flask

# Declaramos 'cache' sin inicializarla inmediatamente
cache = None 
app = Flask(__name__)

def get_hit_count():
    global cache
    
    # Si la caché no está inicializada, intentamos conectarnos
    if cache is None:
        try:
            cache = redis.Redis(host='redis', port=6379, decode_responses=True)
            # Intentamos un ping para verificar la conexión de inmediato
            cache.ping()
        except redis.exceptions.ConnectionError:
            # Si falla el primer intento, lo manejamos más adelante.
            cache = None
            
    # Si la conexión falló o es None, esperamos y reintentamos (ahora dentro del bucle)
    retries = 5
    while retries > 0:
        try:
            # Usamos la conexión establecida o intentamos una nueva si no existe
            if cache:
                return cache.incr('hits')
            else:
                # Si la conexión falló en el chequeo inicial, esperamos y forzamos la reconexión
                time.sleep(0.5)
                cache = redis.Redis(host='redis', port=6379, decode_responses=True)
                return cache.incr('hits')
                
        except redis.exceptions.ConnectionError:
            retries -= 1
            time.sleep(0.5)

    # Si se agotan los reintentos, lanzamos el error (aunque no debería suceder en Kubernetes)
    raise ConnectionError("No se pudo conectar a Redis después de varios intentos.")


@app.route('/')
def hello():
    # Aseguramos que la aplicación no colapse si Redis está caído (mostrando 0 hits)
    try:
        count = get_hit_count()
    except Exception as e:
        count = f"ERROR ({e})"
    
    hostname = socket.gethostname()
    
    # Mensaje de salida con el contador y el host del contenedor
    return f"""
    <h1>¡Hola Mundo!</h1>
    <p>Esta página se ha visitado <strong>{count}</strong> veces.</p>
    <p>Servida desde el contenedor con hostname: <strong>{hostname}</strong></p>
    """

if __name__ == "__main__":
    # Escucha en todas las interfaces, puerto 5000
    app.run(host="0.0.0.0", port=5000)