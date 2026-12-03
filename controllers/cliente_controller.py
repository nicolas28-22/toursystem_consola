from controllers.base_controller import BaseModuleController
from models.cliente_model import ClienteModel
from views.cliente_view import ClienteView


class ClienteController(BaseModuleController):
    def __init__(self):
        super().__init__(
            ClienteModel(),
            ClienteView(),
            {'listar': 'listar_clientes', 'consultar': 'consultar_cliente', 'buscar': 'buscar_clientes', 'insertar': 'registrar_cliente', 'actualizar': 'actualizar_cliente', 'eliminar': 'eliminar_cliente', 'contar': 'contar_clientes'}
        )
