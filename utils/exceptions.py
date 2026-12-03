
class ValidacionError(Exception):
    """Error cuando un dato no cumple las reglas de validacion."""
    pass


class BaseDatosError(Exception):
    """Error controlado durante una operacion con la base de datos."""
    pass
