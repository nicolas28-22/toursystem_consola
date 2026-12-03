
from models.base_model import BaseModel


class ClienteModel(BaseModel):

    def __init__(self):
        super().__init__("cliente", "cliente")

    def registrar_cliente(self, datos):
        return self.insertar(datos)

    def actualizar_cliente(self, datos):
        return self.actualizar(datos)

    def consultar_cliente(self, id_cliente):
        return self.obtener_por_id(id_cliente)

    def listar_clientes(self):
        return self.listar()

    def eliminar_cliente(self, id_cliente):
        return self.eliminar(id_cliente)

    def buscar_clientes(self, texto):
        return self.buscar(texto)

    def contar_clientes(self):
        return self.db.ejecutar_procedimiento("sp_cliente_contar")
