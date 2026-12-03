from controllers.base_controller import BaseModuleController
from models.destino_model import DestinoModel
from views.destino_view import DestinoView


class DestinoController(BaseModuleController):
    def __init__(self):
        super().__init__(
            DestinoModel(),
            DestinoView(),
            {'listar': 'listar_destinos', 'consultar': 'consultar_destino', 'buscar': 'buscar_destinos', 'insertar': 'registrar_destino', 'actualizar': 'actualizar_destino', 'eliminar': 'eliminar_destino', 'contar': 'contar_destinos'}
        )
