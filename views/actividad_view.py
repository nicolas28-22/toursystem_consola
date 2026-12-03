from views.base_view import BaseView


class ActividadView(BaseView):
    nombre = 'Actividades'
    campos = [('Nombre', 'texto'), ('Tipo', 'texto'), ('Duracion', 'texto'), ('Dificultad', 'texto'), ('Equipamiento necesario', 'texto'), ('Restricciones', 'texto'), ('Precio por persona', 'float'), ('Capacidad maxima', 'int'), ('ID del destino', 'int'), ('ID del proveedor', 'int')]
    id_automatico = False
