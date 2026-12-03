from views.base_view import BaseView


class ClienteView(BaseView):
    nombre = 'Clientes'
    campos = [('Tipo de cliente', 'texto'), ('Nombre o razon social', 'texto'), ('Documento', 'texto'), ('Nacionalidad', 'texto'), ('Direccion', 'texto'), ('Telefono', 'texto'), ('Correo', 'texto'), ('Preferencias de viaje', 'texto'), ('Programa de fidelizacion', 'texto')]
    id_automatico = True
