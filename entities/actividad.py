from utils.exceptions import ValidacionError


class Actividad:

    def __init__(self, id_actividad, nombre, tipo, duracion,
                 dificultad, equipamiento_necesario, restricciones,
                 precio_persona, capacidad_maxima, id_destino, id_proveedor):

        self.id_actividad = id_actividad
        self.nombre = nombre
        self.tipo = tipo
        self.duracion = duracion
        self.dificultad = dificultad
        self.equipamiento_necesario = equipamiento_necesario
        self.restricciones = restricciones
        self.precio_persona = precio_persona
        self.capacidad_maxima = capacidad_maxima
        self.id_destino = id_destino
        self.id_proveedor = id_proveedor

    @property
    def id_actividad(self):
        return self.__id_actividad

    @id_actividad.setter
    def id_actividad(self, valor):
        if not isinstance(valor, int) or valor <= 0:
            raise ValidacionError("El ID debe ser un entero positivo.")
        self.__id_actividad = valor

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor or not valor.strip():
            raise ValidacionError("El nombre es obligatorio.")
        self.__nombre = valor.strip()

    @property
    def precio_persona(self):
        return self.__precio_persona

    @precio_persona.setter
    def precio_persona(self, valor):
        if float(valor) < 0:
            raise ValidacionError("El precio no puede ser negativo.")
        self.__precio_persona = float(valor)

    @property
    def capacidad_maxima(self):
        return self.__capacidad_maxima

    @capacidad_maxima.setter
    def capacidad_maxima(self, valor):
        if not isinstance(valor, int) or valor <= 0:
            raise ValidacionError("La capacidad debe ser positiva.")
        self.__capacidad_maxima = valor

    def to_tuple(self):
        return (
            self.id_actividad,
            self.nombre,
            self.tipo,
            self.duracion,
            self.dificultad,
            self.equipamiento_necesario,
            self.restricciones,
            self.precio_persona,
            self.capacidad_maxima,
            self.id_destino,
            self.id_proveedor
        )

    def to_dict(self):
        return {
            "ID_ACTIVIDAD": self.id_actividad,
            "NOMBRE": self.nombre,
            "TIPO": self.tipo,
            "DURACION": self.duracion,
            "DIFICULTAD": self.dificultad,
            "EQUIPAMIENTO_NECESARIO": self.equipamiento_necesario,
            "RESTRICCIONES": self.restricciones,
            "PRECIO_PERSONA": self.precio_persona,
            "CAPACIDAD_MAXIMA": self.capacidad_maxima,
            "ID_DESTINO": self.id_destino,
            "ID_PROVEEDOR": self.id_proveedor
        }

    def __str__(self):
        return (
            f"Actividad {self.id_actividad} | "
            f"{self.nombre} | "
            f"Precio: ${self.precio_persona}"
        )