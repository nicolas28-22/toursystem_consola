
import mysql.connector
import os
from dotenv import load_dotenv
from pathlib import Path

class Database:

    def __init__(self):


        load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env", override=True)

        self.host = os.getenv("DB_HOST")
        self.user = os.getenv("DB_USER")
        self.password = os.getenv("DB_PASSWORD")
        self.database = os.getenv("DB_NAME")
        self.port = int(os.getenv("DB_PORT", 3306))



    def conectar(self):
        try:
            conexion = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port
            )

            if conexion.is_connected():
                return conexion

        except mysql.connector.Error as error:
            raise Exception(f"Error al conectar con MySQL: {error}")

    def ejecutar_procedimiento(self, nombre, parametros=()):
        conexion = None

        try:
            conexion = self.conectar()
            cursor = conexion.cursor(dictionary=True)

            cursor.callproc(nombre, parametros)

            resultados = []

            for resultado in cursor.stored_results():
                resultados.extend(resultado.fetchall())

            conexion.commit()

            return {
                "exito": True,
                "datos": resultados,
                "mensaje": "Operación realizada correctamente"
            }

        except Exception as error:
            if conexion:
                conexion.rollback()

            return {
                "exito": False,
                "datos": [],
                "mensaje": str(error)
            }

        finally:
            if conexion and conexion.is_connected():
                cursor.close()
                conexion.close()
