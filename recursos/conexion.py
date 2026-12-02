import mysql.connector
from mysql.connector import Error

try:
    conexion = mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        port=3306
    )
    if conexion.is_connected():
        print("Conexión OK")
except Error as e:
    print("Error:", e)
