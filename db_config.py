# Importamos el conector de MySQL
import mysql.connector
from mysql.connector import Error

# Esta función crea y retorna una conexión a la base de datos
def get_connection():
    try:
        # Intentamos conectarnos con los datos de MySQL
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",  # Contraseña vacía porque no usas clave
            database="educacion_financiera"
        )
        return connection  # Si funciona, devolvemos la conexión
    except Error as e:
        # Si hay un error, lo mostramos y devolvemos None
        print("Error conectando a MySQL:", e)
        return None

