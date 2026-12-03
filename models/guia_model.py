
from models.base_model import BaseModel


class GuiaModel(BaseModel):

    def __init__(self):
        super().__init__("guia", "guia")

    def registrar_guia(self, datos):
        return self.insertar(datos)

    def actualizar_guia(self, datos):
        return self.actualizar(datos)

    def consultar_guia(self, id_guia):
        return self.obtener_por_id(id_guia)

    def listar_guias(self):
        return self.listar()

    def eliminar_guia(self, id_guia):
        return self.eliminar(id_guia)

    def buscar_guias(self, texto):
        return self.buscar(texto)

    def contar_guias(self):
        return self.db.ejecutar_procedimiento("sp_guia_contar")
