
from models.database import Database


class BaseModel:

    def __init__(self, nombre_tabla, nombre_procedimiento):
        self.db = Database()
        self.nombre_tabla = nombre_tabla
        self.nombre_procedimiento = nombre_procedimiento

    def listar(self):
        return self.db.ejecutar_procedimiento(
            f"sp_{self.nombre_procedimiento}_listar"
        )

    def obtener_por_id(self, identificador):
        return self.db.ejecutar_procedimiento(
            f"sp_{self.nombre_procedimiento}_por_id",
            (identificador,)
        )

    def eliminar(self, identificador):
        return self.db.ejecutar_procedimiento(
            f"sp_{self.nombre_procedimiento}_eliminar",
            (identificador,)
        )

    def buscar(self, texto):
        return self.db.ejecutar_procedimiento(
            f"sp_{self.nombre_procedimiento}_buscar",
            (texto,)
        )

    def insertar(self, parametros):
        return self.db.ejecutar_procedimiento(
            f"sp_{self.nombre_procedimiento}_insertar",
            parametros
        )

    def actualizar(self, parametros):
        return self.db.ejecutar_procedimiento(
            f"sp_{self.nombre_procedimiento}_actualizar",
            parametros
        )
