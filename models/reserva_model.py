
from models.base_model import BaseModel


class ReservaModel(BaseModel):

    def __init__(self):
        super().__init__("reserva", "reserva")

    def registrar_reserva(self, datos):
        return self.insertar(datos)

    def actualizar_reserva(self, datos):
        return self.actualizar(datos)

    def consultar_reserva(self, id_reserva):
        return self.obtener_por_id(id_reserva)

    def listar_reservas(self):
        return self.listar()

    def eliminar_reserva(self, id_reserva):
        return self.eliminar(id_reserva)

    def buscar_reservas(self, texto):
        return self.buscar(texto)

    def contar_reservas(self):
        return self.db.ejecutar_procedimiento("sp_reserva_contar")
