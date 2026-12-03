from controllers.base_controller import BaseModuleController
from models.alojamiento_model import AlojamientoModel
from views.alojamiento_view import AlojamientoView


class AlojamientoController(BaseModuleController):
    def __init__(self):
        super().__init__(
            AlojamientoModel(),
            AlojamientoView(),
            {'listar': 'listar_alojamientos', 'consultar': 'consultar_alojamiento', 'buscar': 'buscar_alojamientos', 'insertar': 'registrar_alojamiento', 'actualizar': 'actualizar_alojamiento', 'eliminar': 'eliminar_alojamiento', 'contar': 'contar_alojamientos'}
        )
