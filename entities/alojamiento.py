from utils.exceptions import ValidacionError


class Alojamiento:

    def __init__(self, id_alojamiento, nombre_comercial, tipo,
                 categoria_estrellas, direccion, latitud, longitud,
                 telefono, correo, caracteristicas_habitaciones,
                 servicios_disponibles, politica_cancelacion,
                 comision_acordada, id_destino):

        self.id_alojamiento = id_alojamiento
        self.nombre_comercial = nombre_comercial
        self.tipo = tipo
        self.categoria_estrellas = categoria_estrellas
        self.direccion = direccion
        self.latitud = latitud
        self.longitud = longitud
        self.telefono = telefono
        self.correo = correo
        self.caracteristicas_habitaciones = caracteristicas_habitaciones
        self.servicios_disponibles = servicios_disponibles
        self.politica_cancelacion = politica_cancelacion
        self.comision_acordada = comision_acordada
        self.id_destino = id_destino

    @property
    def id_alojamiento(self):
        return self.__id_alojamiento

    @id_alojamiento.setter
    def id_alojamiento(self, valor):
        if not isinstance(valor, int) or valor <= 0:
            raise ValidacionError("El ID debe ser un entero positivo.")
        self.__id_alojamiento = valor

    @property
    def nombre_comercial(self):
        return self.__nombre_comercial

    @nombre_comercial.setter
    def nombre_comercial(self, valor):
        if not valor or not valor.strip():
            raise ValidacionError("El nombre comercial es obligatorio.")
        self.__nombre_comercial = valor.strip()

    @property
    def categoria_estrellas(self):
        return self.__categoria_estrellas

    @categoria_estrellas.setter
    def categoria_estrellas(self, valor):
        if not isinstance(valor, int) or not 1 <= valor <= 5:
            raise ValidacionError("La categoría debe estar entre 1 y 5 estrellas.")
        self.__categoria_estrellas = valor

    def to_tuple(self):
        return (
            self.id_alojamiento,
            self.nombre_comercial,
            self.tipo,
            self.categoria_estrellas,
            self.direccion,
            self.latitud,
            self.longitud,
            self.telefono,
            self.correo,
            self.caracteristicas_habitaciones,
            self.servicios_disponibles,
            self.politica_cancelacion,
            self.comision_acordada,
            self.id_destino
        )

    def to_dict(self):
        return {
            "ID_ALOJAMIENTO": self.id_alojamiento,
            "NOMBRE_COMERCIAL": self.nombre_comercial,
            "TIPO": self.tipo,
            "CATEGORIA_ESTRELLAS": self.categoria_estrellas,
            "DIRECCION": self.direccion,
            "LATITUD": self.latitud,
            "LONGITUD": self.longitud,
            "TELEFONO": self.telefono,
            "CORREO": self.correo,
            "CARACTERISTICAS_HABITACIONES": self.caracteristicas_habitaciones,
            "SERVICIOS_DISPONIBLES": self.servicios_disponibles,
            "POLITICA_CANCELACION": self.politica_cancelacion,
            "COMISION_ACORDADA": self.comision_acordada,
            "ID_DESTINO": self.id_destino
        }

    def __str__(self):
        return (
            f"Alojamiento {self.id_alojamiento} | "
            f"{self.nombre_comercial} | "
            f"{self.categoria_estrellas} estrellas"
        )