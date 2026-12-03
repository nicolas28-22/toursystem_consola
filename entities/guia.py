
from utils.exceptions import ValidacionError


class Guia:

    def __init__(
        self,
        id_guia,
        nombres,
        apellidos,
        documento_identidad,
        fecha_nacimiento="",
        nacionalidad="",
        especialidades="",
        evaluacion_desempeno=0,
        disponibilidad="",
        foto=""
    ):
        self.id_guia = id_guia
        self.nombres = nombres
        self.apellidos = apellidos
        self.documento_identidad = documento_identidad
        self.fecha_nacimiento = fecha_nacimiento
        self.nacionalidad = nacionalidad
        self.especialidades = especialidades
        self.evaluacion_desempeno = evaluacion_desempeno
        self.disponibilidad = disponibilidad
        self.foto = foto

    @property
    def id_guia(self):
        return self.__id_guia

    @id_guia.setter
    def id_guia(self, valor):
        if valor is None or int(valor) <= 0:
            raise ValidacionError("El ID del guía debe ser mayor que cero.")
        self.__id_guia = int(valor)

    @property
    def nombres(self):
        return self.__nombres

    @nombres.setter
    def nombres(self, valor):
        if not valor or not valor.strip():
            raise ValidacionError("Los nombres son obligatorios.")
        self.__nombres = valor.strip()

    @property
    def apellidos(self):
        return self.__apellidos

    @apellidos.setter
    def apellidos(self, valor):
        if not valor or not valor.strip():
            raise ValidacionError("Los apellidos son obligatorios.")
        self.__apellidos = valor.strip()

    @property
    def documento_identidad(self):
        return self.__documento_identidad

    @documento_identidad.setter
    def documento_identidad(self, valor):
        if not valor or not str(valor).strip():
            raise ValidacionError("El documento es obligatorio.")
        self.__documento_identidad = str(valor).strip()

    @property
    def evaluacion_desempeno(self):
        return self.__evaluacion_desempeno

    @evaluacion_desempeno.setter
    def evaluacion_desempeno(self, valor):
        valor = float(valor)
        if valor < 0 or valor > 5:
            raise ValidacionError("La evaluación debe estar entre 0 y 5.")
        self.__evaluacion_desempeno = valor

    def to_tuple(self):
        return (
            self.id_guia,
            self.nombres,
            self.apellidos,
            self.documento_identidad,
            self.fecha_nacimiento,
            self.nacionalidad,
            self.especialidades,
            self.evaluacion_desempeno,
            self.disponibilidad,
            self.foto
        )

    def to_dict(self):
        return {
            "id_guia": self.id_guia,
            "nombres": self.nombres,
            "apellidos": self.apellidos,
            "documento_identidad": self.documento_identidad,
            "fecha_nacimiento": self.fecha_nacimiento,
            "nacionalidad": self.nacionalidad,
            "especialidades": self.especialidades,
            "evaluacion_desempeno": self.evaluacion_desempeno,
            "disponibilidad": self.disponibilidad,
            "foto": self.foto
        }

    def __str__(self):
        return f"Guía: {self.nombres} {self.apellidos} - Documento: {self.documento_identidad}"
