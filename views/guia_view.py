from views.base_view import BaseView


class GuiaView(BaseView):
    nombre = 'Guias'
    campos = [('Nombres', 'texto'), ('Apellidos', 'texto'), ('Documento de identidad', 'texto'), ('Fecha de nacimiento (AAAA-MM-DD)', 'texto'), ('Nacionalidad', 'texto'), ('Especialidades', 'texto'), ('Evaluacion de desempeno', 'float'), ('Disponibilidad', 'texto'), ('Fotografia', 'texto')]
    id_automatico = False
