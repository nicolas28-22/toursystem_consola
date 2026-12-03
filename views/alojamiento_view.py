from views.base_view import BaseView


class AlojamientoView(BaseView):
    nombre = 'Alojamientos'
    campos = [('Nombre comercial', 'texto'), ('Tipo', 'texto'), ('Categoria de estrellas', 'int'), ('Direccion', 'texto'), ('Latitud', 'float'), ('Longitud', 'float'), ('Telefono', 'texto'), ('Correo', 'texto'), ('Caracteristicas de habitaciones', 'texto'), ('Servicios disponibles', 'texto'), ('Politica de cancelacion', 'texto'), ('Comision acordada', 'float'), ('ID del destino', 'int')]
    id_automatico = False
