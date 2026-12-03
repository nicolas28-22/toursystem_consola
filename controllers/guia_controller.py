from controllers.base_controller import BaseModuleController
from models.guia_model import GuiaModel
from views.guia_view import GuiaView


class GuiaController(BaseModuleController):
    def __init__(self):
        super().__init__(
            GuiaModel(),
            GuiaView(),
            {'listar': 'listar_guias', 'consultar': 'consultar_guia', 'buscar': 'buscar_guias', 'insertar': 'registrar_guia', 'actualizar': 'actualizar_guia', 'eliminar': 'eliminar_guia', 'contar': 'contar_guias'}
        )
