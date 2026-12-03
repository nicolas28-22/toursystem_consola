from controllers.base_controller import BaseModuleController
from models.reserva_model import ReservaModel
from views.reserva_view import ReservaView


class ReservaController(BaseModuleController):
    def __init__(self):
        super().__init__(
            ReservaModel(),
            ReservaView(),
            {'listar': 'listar_reservas', 'consultar': 'consultar_reserva', 'buscar': 'buscar_reservas', 'insertar': 'registrar_reserva', 'actualizar': 'actualizar_reserva', 'eliminar': 'eliminar_reserva', 'contar': 'contar_reservas'}
        )
