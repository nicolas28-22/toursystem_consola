from views.base_view import BaseView


class PaqueteTuristicoView(BaseView):
    nombre = 'Paquetes turisticos'
    campos = [('Nombre comercial', 'texto'), ('Duracion en dias', 'int'), ('Duracion en noches', 'int'), ('Tipo de transporte', 'texto'), ('Categoria de alojamiento', 'texto'), ('Regimen alimenticio', 'texto'), ('Precio base', 'float'), ('Temporadas disponibles', 'texto'), ('Minimo de participantes', 'int'), ('Nivel de dificultad', 'texto')]
    id_automatico = False
