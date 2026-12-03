from views.consola_view import ConsolaView
from controllers.cliente_controller import ClienteController
from controllers.guia_controller import GuiaController
from controllers.destino_controller import DestinoController
from controllers.paquete_turistico_controller import PaqueteTuristicoController
from controllers.reserva_controller import ReservaController
from controllers.actividad_controller import ActividadController
from controllers.alojamiento_controller import AlojamientoController


class ConsolaController:
    """Controlador principal: dirige al controlador propio de cada modulo."""

    def __init__(self):
        self.vista = ConsolaView()
        self.controladores = {
            "1": ClienteController(),
            "2": GuiaController(),
            "3": DestinoController(),
            "4": PaqueteTuristicoController(),
            "5": ReservaController(),
            "6": ActividadController(),
            "7": AlojamientoController()
        }

    def ejecutar(self):
        while True:
            opcion = self.vista.mostrar_menu_principal()
            if opcion == "0":
                self.vista.mostrar_mensaje("Gracias por utilizar TOURSYSTEM.")
                break
            controlador = self.controladores.get(opcion)
            if controlador:
                controlador.ejecutar()
            else:
                self.vista.mostrar_mensaje("Opcion no valida.")
