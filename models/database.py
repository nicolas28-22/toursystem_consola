
import mysql.connector
import os
from pathlib import Path
from dotenv import load_dotenv


class Database:

    def __init__(self):
        ruta_env = Path(__file__).resolve().parent.parent / ".env"
        load_dotenv(dotenv_path=ruta_env, override=True)

        self.host = os.getenv("DB_HOST", "127.0.0.1")
        self.user = os.getenv("DB_USER", "root")
        self.password = os.getenv("DB_PASSWORD", "")
        self.database = os.getenv("DB_NAME", "toursystem")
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

            return conexion

        except mysql.connector.Error as error:
            raise Exception(f"Error al conectar con MySQL: {error}")

    def probar_conexion(self):
        conexion = None

        try:
            conexion = self.conectar()

            if conexion.is_connected():
                cursor = conexion.cursor()
                cursor.execute("SELECT DATABASE()")
                resultado = cursor.fetchone()

                print("CONEXION EXITOSA")
                print("Base de datos:", resultado[0])

                cursor.close()
                return True

        except Exception as error:
            print("ERROR DE CONEXION:", error)
            return False

        finally:
            if conexion and conexion.is_connected():
                conexion.close()

    def ejecutar_procedimiento(self, nombre, parametros=()):
        conexion = None
        cursor = None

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
                "mensaje": "Operacion realizada correctamente"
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
            if cursor:
                cursor.close()

            if conexion and conexion.is_connected():
                conexion.close()
