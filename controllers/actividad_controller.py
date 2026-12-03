from controllers.base_controller import BaseModuleController
from models.actividad_model import ActividadModel
from views.actividad_view import ActividadView


class ActividadController(BaseModuleController):
    def __init__(self):
        super().__init__(
            ActividadModel(),
            ActividadView(),
            {'listar': 'listar_actividades', 'consultar': 'consultar_actividad', 'buscar': 'buscar_actividades', 'insertar': 'registrar_actividad', 'actualizar': 'actualizar_actividad', 'eliminar': 'eliminar_actividad', 'contar': 'contar_actividades'}
        )
