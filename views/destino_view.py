from views.base_view import BaseView


class DestinoView(BaseView):
    nombre = 'Destinos'
    campos = [('Nombre', 'texto'), ('Pais', 'texto'), ('Region', 'texto'), ('Latitud', 'float'), ('Longitud', 'float'), ('Tipo', 'texto'), ('Descripcion', 'texto'), ('Temporadas recomendadas', 'texto'), ('Nivel de popularidad', 'texto'), ('Restricciones', 'texto')]
    id_automatico = False
