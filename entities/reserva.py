from utils.exceptions import ValidacionError


class Reserva:

    def __init__(self, id_reserva, fecha_creacion, fecha_inicio,
                 fecha_fin, adultos, ninos, solicitudes_especiales,
                 precio_total, forma_pago, saldo_pendiente,
                 estado, id_cliente, id_paquete):

        self.id_reserva = id_reserva
        self.fecha_creacion = fecha_creacion
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.adultos = adultos
        self.ninos = ninos
        self.solicitudes_especiales = solicitudes_especiales
        self.precio_total = precio_total
        self.forma_pago = forma_pago
        self.saldo_pendiente = saldo_pendiente
        self.estado = estado
        self.id_cliente = id_cliente
        self.id_paquete = id_paquete

    @property
    def id_reserva(self):
        return self.__id_reserva

    @id_reserva.setter
    def id_reserva(self, valor):
        if not isinstance(valor, int) or valor <= 0:
            raise ValidacionError("El ID de reserva debe ser un entero positivo.")
        self.__id_reserva = valor

    @property
    def adultos(self):
        return self.__adultos

    @adultos.setter
    def adultos(self, valor):
        if not isinstance(valor, int) or valor < 0:
            raise ValidacionError("La cantidad de adultos no es válida.")
        self.__adultos = valor

    @property
    def ninos(self):
        return self.__ninos

    @ninos.setter
    def ninos(self, valor):
        if not isinstance(valor, int) or valor < 0:
            raise ValidacionError("La cantidad de niños no es válida.")
        self.__ninos = valor

    @property
    def precio_total(self):
        return self.__precio_total

    @precio_total.setter
    def precio_total(self, valor):
        if float(valor) < 0:
            raise ValidacionError("El precio total no puede ser negativo.")
        self.__precio_total = float(valor)

    @property
    def estado(self):
        return self.__estado

    @estado.setter
    def estado(self, valor):
        estados = ["pendiente", "pagada", "cancelada"]
        if valor.lower() not in estados:
            raise ValidacionError("El estado de la reserva no es válido.")
        self.__estado = valor.lower()

    def to_tuple(self):
        return (
            self.id_reserva,
            self.fecha_creacion,
            self.fecha_inicio,
            self.fecha_fin,
            self.adultos,
            self.ninos,
            self.solicitudes_especiales,
            self.precio_total,
            self.forma_pago,
            self.saldo_pendiente,
            self.estado,
            self.id_cliente,
            self.id_paquete
        )

    def to_dict(self):
        return {
            "ID_RESERVA": self.id_reserva,
            "FECHA_CREACION": self.fecha_creacion,
            "FECHA_INICIO": self.fecha_inicio,
            "FECHA_FIN": self.fecha_fin,
            "ADULTOS": self.adultos,
            "NINOS": self.ninos,
            "SOLICITUDES_ESPECIALES": self.solicitudes_especiales,
            "PRECIO_TOTAL": self.precio_total,
            "FORMA_PAGO": self.forma_pago,
            "SALDO_PENDIENTE": self.saldo_pendiente,
            "ESTADO": self.estado,
            "ID_CLIENTE": self.id_cliente,
            "ID_PAQUETE": self.id_paquete
        }

    def __str__(self):
        return (
            f"Reserva {self.id_reserva} | "
            f"Estado: {self.estado} | "
            f"Total: ${self.precio_total}"
        )
    