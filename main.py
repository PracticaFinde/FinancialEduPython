# Importamos FastAPI para crear la API
from fastapi import FastAPI

# Importamos la función que obtiene la conexión a la base de datos
from db_config import get_connection

# Creamos la instancia principal de la API
app = FastAPI()

# Ruta principal: muestra un mensaje cuando accedemos al inicio de la API
@app.get("/")
def home():
    return {"mensaje": "API de Educación Financiera funcionando"}

# Ruta para obtener la lista de usuarios desde la base de datos
@app.get("/usuarios")
def obtener_usuarios():
    
    # Obtenemos la conexión a MySQL
    connection = get_connection()

    # Si la conexión falla, enviamos un error
    if connection is None:
        return {"error": "No se pudo conectar a MySQL"}

    # Creamos un cursor para ejecutar consultas SQL
    cursor = connection.cursor(dictionary=True)

    # Ejecutamos el SELECT para obtener todos los usuarios
    cursor.execute("SELECT * FROM usuarios")

    # Guardamos los datos obtenidos
    resultado = cursor.fetchall()

    # Cerramos cursor y conexión
    cursor.close()
    connection.close()

    # Retornamos los datos al cliente
    return resultado

