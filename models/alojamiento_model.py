from models.base_model import BaseModel


class AlojamientoModel(BaseModel):

    def __init__(self):
        super().__init__("alojamiento", "alojamiento")

    def registrar_alojamiento(self, datos):
        return self.insertar(datos)

    def actualizar_alojamiento(self, datos):
        return self.actualizar(datos)

    def consultar_alojamiento(self, id_alojamiento):
        return self.obtener_por_id(id_alojamiento)

    def listar_alojamientos(self):
        return self.listar()

    def eliminar_alojamiento(self, id_alojamiento):
        return self.eliminar(id_alojamiento)

    def buscar_alojamientos(self, texto):
        return self.buscar(texto)

    def contar_alojamientos(self):
        return self.db.ejecutar_procedimiento(
            "sp_alojamiento_contar"
        )