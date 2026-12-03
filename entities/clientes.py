
from utils.exceptions import ValidacionError


class Cliente:

    def __init__(
        self,
        tipo_cliente,
        nombre_razon_social,
        documento,
        nacionalidad="",
        direccion="",
        telefono="",
        correo="",
        preferencias_viaje="",
        programa_fidelizacion=""
    ):
        self.tipo_cliente = tipo_cliente
        self.nombre_razon_social = nombre_razon_social
        self.documento = documento
        self.nacionalidad = nacionalidad
        self.direccion = direccion
        self.telefono = telefono
        self.correo = correo
        self.preferencias_viaje = preferencias_viaje
        self.programa_fidelizacion = programa_fidelizacion

    @property
    def tipo_cliente(self):
        return self.__tipo_cliente

    @tipo_cliente.setter
    def tipo_cliente(self, valor):
        if not valor or not valor.strip():
            raise ValidacionError("El tipo de cliente es obligatorio.")
        if len(valor) > 30:
            raise ValidacionError("El tipo de cliente supera 30 caracteres.")
        self.__tipo_cliente = valor.strip()

    @property
    def nombre_razon_social(self):
        return self.__nombre_razon_social

    @nombre_razon_social.setter
    def nombre_razon_social(self, valor):
        if not valor or not valor.strip():
            raise ValidacionError("El nombre del cliente es obligatorio.")
        if len(valor) > 150:
            raise ValidacionError("El nombre supera 150 caracteres.")
        self.__nombre_razon_social = valor.strip()

    @property
    def documento(self):
        return self.__documento

    @documento.setter
    def documento(self, valor):
        if not valor or not valor.strip():
            raise ValidacionError("El documento es obligatorio.")
        if len(valor) > 30:
            raise ValidacionError("El documento supera 30 caracteres.")
        self.__documento = valor.strip()

    @property
    def correo(self):
        return self.__correo

    @correo.setter
    def correo(self, valor):
        valor = valor.strip()

        if valor and ("@" not in valor or "." not in valor.split("@")[-1]):
            raise ValidacionError("El correo electrónico no es válido.")

        if len(valor) > 100:
            raise ValidacionError("El correo supera 100 caracteres.")

        self.__correo = valor

    def to_tuple(self):
        return (
            self.tipo_cliente,
            self.nombre_razon_social,
            self.documento,
            self.nacionalidad,
            self.direccion,
            self.telefono,
            self.correo,
            self.preferencias_viaje,
            self.programa_fidelizacion
        )

    def to_dict(self):
        return {
            "tipo_cliente": self.tipo_cliente,
            "nombre_razon_social": self.nombre_razon_social,
            "documento": self.documento,
            "nacionalidad": self.nacionalidad,
            "direccion": self.direccion,
            "telefono": self.telefono,
            "correo": self.correo,
            "preferencias_viaje": self.preferencias_viaje,
            "programa_fidelizacion": self.programa_fidelizacion
        }

    def __str__(self):
        return f"Cliente: {self.nombre_razon_social} - Documento: {self.documento}"
