
from models.base_model import BaseModel


class DestinoModel(BaseModel):

    def __init__(self):
        super().__init__("destino", "destino")

    def registrar_destino(self, datos):
        return self.insertar(datos)

    def actualizar_destino(self, datos):
        return self.actualizar(datos)

    def consultar_destino(self, id_destino):
        return self.obtener_por_id(id_destino)

    def listar_destinos(self):
        return self.listar()

    def eliminar_destino(self, id_destino):
        return self.eliminar(id_destino)

    def buscar_destinos(self, texto):
        return self.buscar(texto)

    def contar_destinos(self):
        return self.db.ejecutar_procedimiento("sp_destino_contar")
