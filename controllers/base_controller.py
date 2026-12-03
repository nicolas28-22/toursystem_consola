class BaseModuleController:
    """Coordina una vista especifica con su modelo correspondiente."""

    def __init__(self, modelo, vista, metodos):
        self.modelo = modelo
        self.vista = vista
        self.metodos = metodos

    def ejecutar(self):
        while True:
            opcion = self.vista.mostrar_menu()
            if opcion == "0":
                break
            try:
                if opcion == "1":
                    self.registrar()
                elif opcion == "2":
                    self._ejecutar_modelo("listar")
                elif opcion == "3":
                    self._ejecutar_modelo("consultar", self.vista.pedir_id())
                elif opcion == "4":
                    self._ejecutar_modelo("buscar", self.vista.pedir_texto())
                elif opcion == "5":
                    self.actualizar()
                elif opcion == "6":
                    self._ejecutar_modelo("eliminar", self.vista.pedir_id())
                elif opcion == "7":
                    self._ejecutar_modelo("contar")
                else:
                    self.vista.mostrar_mensaje("Opcion no valida.")
            except (ValueError, TypeError) as error:
                self.vista.mostrar_mensaje(f"Dato invalido: {error}")
            except Exception as error:
                self.vista.mostrar_mensaje(f"Error inesperado: {error}")

    def _ejecutar_modelo(self, operacion, *args):
        metodo = getattr(self.modelo, self.metodos[operacion])
        resultado = metodo(*args)
        self.vista.mostrar_resultado(resultado)

    def registrar(self):
        datos = self.vista.pedir_datos()
        if self.vista.id_automatico:
            parametros = datos
        else:
            identificador = self.vista.pedir_id()
            parametros = (identificador,) + datos
        self._ejecutar_modelo("insertar", parametros)

    def actualizar(self):
        identificador = self.vista.pedir_id()
        datos = self.vista.pedir_datos()
        parametros = datos + (identificador,)
        self._ejecutar_modelo("actualizar", parametros)
