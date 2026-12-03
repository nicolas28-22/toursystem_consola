
from models.base_model import BaseModel


class PaqueteTuristicoModel(BaseModel):

    def __init__(self):
        super().__init__("paquete_turistico", "paquete_turistico")

    def registrar_paquete(self, datos):
        return self.insertar(datos)

    def actualizar_paquete(self, datos):
        return self.actualizar(datos)

    def consultar_paquete(self, id_paquete):
        return self.obtener_por_id(id_paquete)

    def listar_paquetes(self):
        return self.listar()

    def eliminar_paquete(self, id_paquete):
        return self.eliminar(id_paquete)

    def buscar_paquetes(self, texto):
        return self.buscar(texto)

    def contar_paquetes(self):
        return self.db.ejecutar_procedimiento("sp_paquete_turistico_contar")
