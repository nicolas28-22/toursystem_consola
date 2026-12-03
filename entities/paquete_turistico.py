
from utils.exceptions import ValidacionError


class PaqueteTuristico:

    def __init__(
        self,
        id_paquete,
        nombre_comercial,
        duracion_dias,
        duracion_noches,
        tipo_transporte="",
        categoria_alojamiento="",
        regimen_alimenticio="",
        precio_base=0,
        temporadas_disponibles="",
        minimo_participantes=1,
        nivel_dificultad=""
    ):
        self.id_paquete = id_paquete
        self.nombre_comercial = nombre_comercial
        self.duracion_dias = duracion_dias
        self.duracion_noches = duracion_noches
        self.tipo_transporte = tipo_transporte
        self.categoria_alojamiento = categoria_alojamiento
        self.regimen_alimenticio = regimen_alimenticio
        self.precio_base = precio_base
        self.temporadas_disponibles = temporadas_disponibles
        self.minimo_participantes = minimo_participantes
        self.nivel_dificultad = nivel_dificultad

    @property
    def id_paquete(self):
        return self.__id_paquete

    @id_paquete.setter
    def id_paquete(self, valor):
        if valor is None or int(valor) <= 0:
            raise ValidacionError("El ID debe ser mayor que cero.")
        self.__id_paquete = int(valor)

    @property
    def nombre_comercial(self):
        return self.__nombre_comercial

    @nombre_comercial.setter
    def nombre_comercial(self, valor):
        if not valor or not valor.strip():
            raise ValidacionError("El nombre del paquete es obligatorio.")
        self.__nombre_comercial = valor.strip()

    @property
    def precio_base(self):
        return self.__precio_base

    @precio_base.setter
    def precio_base(self, valor):
        valor = float(valor)
        if valor <= 0:
            raise ValidacionError("El precio debe ser mayor que cero.")
        self.__precio_base = valor

    def to_tuple(self):
        return (
            self.id_paquete,
            self.nombre_comercial,
            self.duracion_dias,
            self.duracion_noches,
            self.tipo_transporte,
            self.categoria_alojamiento,
            self.regimen_alimenticio,
            self.precio_base,
            self.temporadas_disponibles,
            self.minimo_participantes,
            self.nivel_dificultad
        )

    def to_dict(self):
        return {
            "id_paquete": self.id_paquete,
            "nombre_comercial": self.nombre_comercial,
            "duracion_dias": self.duracion_dias,
            "duracion_noches": self.duracion_noches,
            "tipo_transporte": self.tipo_transporte,
            "categoria_alojamiento": self.categoria_alojamiento,
            "regimen_alimenticio": self.regimen_alimenticio,
            "precio_base": self.precio_base,
            "temporadas_disponibles": self.temporadas_disponibles,
            "minimo_participantes": self.minimo_participantes,
            "nivel_dificultad": self.nivel_dificultad
        }

    def __str__(self):
        return f"Paquete: {self.nombre_comercial} - Precio: ${self.precio_base:,.0f}"
