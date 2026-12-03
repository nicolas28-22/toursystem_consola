from models.base_model import BaseModel


class ActividadModel(BaseModel):

    def __init__(self):
        super().__init__("actividad", "actividad")

    def registrar_actividad(self, datos):
        return self.insertar(datos)

    def actualizar_actividad(self, datos):
        return self.actualizar(datos)

    def consultar_actividad(self, id_actividad):
        return self.obtener_por_id(id_actividad)

    def listar_actividades(self):
        return self.listar()

    def eliminar_actividad(self, id_actividad):
        return self.eliminar(id_actividad)

    def buscar_actividades(self, texto):
        return self.buscar(texto)

    def contar_actividades(self):
        return self.db.ejecutar_procedimiento("sp_actividad_contar")
    