from controllers.base_controller import BaseModuleController
from models.paquete_turistico_model import PaqueteTuristicoModel
from views.paquete_turistico_view import PaqueteTuristicoView


class PaqueteTuristicoController(BaseModuleController):
    def __init__(self):
        super().__init__(
            PaqueteTuristicoModel(),
            PaqueteTuristicoView(),
            {'listar': 'listar_paquetes', 'consultar': 'consultar_paquete', 'buscar': 'buscar_paquetes', 'insertar': 'registrar_paquete', 'actualizar': 'actualizar_paquete', 'eliminar': 'eliminar_paquete', 'contar': 'contar_paquetes'}
        )
