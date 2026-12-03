from views.base_view import BaseView


class ReservaView(BaseView):
    nombre = 'Reservas'
    campos = [('Fecha de creacion (AAAA-MM-DD)', 'texto'), ('Fecha de inicio (AAAA-MM-DD)', 'texto'), ('Fecha de fin (AAAA-MM-DD)', 'texto'), ('Cantidad de adultos', 'int'), ('Cantidad de ninos', 'int'), ('Solicitudes especiales', 'texto'), ('Precio total', 'float'), ('Forma de pago', 'texto'), ('Saldo pendiente', 'float'), ('Estado', 'texto'), ('ID del cliente', 'int'), ('ID del paquete', 'int')]
    id_automatico = False
