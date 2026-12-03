
class ConsolaView:

    def mostrar_menu_principal(self):
        print("\n======================================")
        print("       SISTEMA TOURSYSTEM")
        print("======================================")
        print("1. Clientes")
        print("2. Guias")
        print("3. Destinos")
        print("4. Paquetes turisticos")
        print("5. Reservas")
        print("6. Actividades")
        print("7. Alojamientos")
        print("0. Salir")
        print("======================================")

        return input("Seleccione una opcion: ")

    def mostrar_menu_modulo(self, nombre):
        print(f"\n========== GESTION DE {nombre.upper()} ==========")
        print("1. Registrar")
        print("2. Listar")
        print("3. Consultar por ID")
        print("4. Buscar")
        print("5. Actualizar")
        print("6. Eliminar")
        print("7. Contar registros")
        print("0. Volver")

        return input("Seleccione una opcion: ")

    def pedir_id(self):
        return int(input("Ingrese el ID: "))

    def pedir_texto(self):
        return input("Ingrese el texto a buscar: ")

    def pedir_datos(self, campos):
        datos = []

        for campo, tipo in campos:
            valor = input(f"Ingrese {campo}: ")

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

        if resultado["exito"]:
            print(resultado["mensaje"])

            for registro in resultado["datos"]:
                print(registro)
        else:
            print("Error:", resultado["mensaje"])

    def mostrar_mensaje(self, mensaje):
        print("\n" + mensaje)
