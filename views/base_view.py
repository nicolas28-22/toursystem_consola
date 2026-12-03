class BaseView:
    """Funciones comunes para las vistas de consola."""

    nombre = "Modulo"
    campos = []
    id_automatico = False

    def mostrar_menu(self):
        print(f"\n========== GESTION DE {self.nombre.upper()} ==========")
        print("1. Registrar")
        print("2. Listar")
        print("3. Consultar por ID")
        print("4. Buscar")
        print("5. Actualizar")
        print("6. Eliminar")
        print("7. Contar registros")
        print("0. Volver")
        return input("Seleccione una opcion: ").strip()

    def pedir_id(self):
        return int(input("Ingrese el ID: "))

    def pedir_texto(self):
        return input("Ingrese el texto a buscar: ").strip()

    def pedir_datos(self):
        datos = []
        for campo, tipo in self.campos:
            valor = input(f"Ingrese {campo}: ").strip()
            if valor == "":
                datos.append(None)
            elif tipo == "int":
                datos.append(int(valor))
            elif tipo == "float":
                datos.append(float(valor))
            else:
                datos.append(valor)
        return tuple(datos)

    def mostrar_resultado(self, resultado):
        print("\n========== RESULTADO ==========")
        if resultado.get("exito"):
            print(resultado.get("mensaje", "Operacion realizada correctamente"))
            datos = resultado.get("datos", [])
            if datos:
                for registro in datos:
                    print(registro)
            else:
                print("No se encontraron registros.")
        else:
            print("Error:", resultado.get("mensaje", "Error desconocido"))

    def mostrar_mensaje(self, mensaje):
        print("\n" + mensaje)
