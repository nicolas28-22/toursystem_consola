
from utils.exceptions import ValidacionError


class Destino:

    def __init__(
        self,
        id_destino,
        nombre,
        pais,
        region="",
        latitud=None,
        longitud=None,
        tipo="",
        descripcion="",
        temporadas_recomendadas="",
        nivel_popularidad="",
        restricciones=""
    ):
        self.id_destino = id_destino
        self.nombre = nombre
        self.pais = pais
        self.region = region
        self.latitud = latitud
        self.longitud = longitud
        self.tipo = tipo
        self.descripcion = descripcion
        self.temporadas_recomendadas = temporadas_recomendadas
        self.nivel_popularidad = nivel_popularidad
        self.restricciones = restricciones

    @property
    def id_destino(self):
        return self.__id_destino

    @id_destino.setter
    def id_destino(self, valor):
        if valor is None or int(valor) <= 0:
            raise ValidacionError("El ID del destino debe ser mayor que cero.")
        self.__id_destino = int(valor)

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor or not valor.strip():
            raise ValidacionError("El nombre del destino es obligatorio.")
        self.__nombre = valor.strip()

    @property
    def pais(self):
        return self.__pais

    @pais.setter
    def pais(self, valor):
        if not valor or not valor.strip():
            raise ValidacionError("El país es obligatorio.")
        self.__pais = valor.strip()

    def to_tuple(self):
        return (
            self.id_destino,
            self.nombre,
            self.pais,
            self.region,
            self.latitud,
            self.longitud,
            self.tipo,
            self.descripcion,
            self.temporadas_recomendadas,
            self.nivel_popularidad,
            self.restricciones
        )

    def to_dict(self):
        return {
            "id_destino": self.id_destino,
            "nombre": self.nombre,
            "pais": self.pais,
            "region": self.region,
            "latitud": self.latitud,
            "longitud": self.longitud,
            "tipo": self.tipo,
            "descripcion": self.descripcion,
            "temporadas_recomendadas": self.temporadas_recomendadas,
            "nivel_popularidad": self.nivel_popularidad,
            "restricciones": self.restricciones
        }

    def __str__(self):
        return f"Destino: {self.nombre} - País: {self.pais}"
