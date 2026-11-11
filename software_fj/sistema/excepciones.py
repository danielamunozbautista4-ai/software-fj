"""Jerarquía de excepciones personalizadas de Software FJ.

Todas heredan de SoftwareFJError, así el programa puede capturar en un solo
lugar cualquier error controlado propio del sistema.
"""


class SoftwareFJError(Exception):
    """Excepción base del sistema."""

    codigo = "ERR_GENERAL"

    def __init__(self, mensaje: str):
        super().__init__(mensaje)
        self.mensaje = mensaje

    def __str__(self) -> str:
        return f"[{self.codigo}] {self.mensaje}"


class ValidacionError(SoftwareFJError):
    """Datos con formato, tipo o rango inválido."""

    codigo = "ERR_VALIDACION"


class ParametroFaltanteError(ValidacionError):
    """Falta un parámetro obligatorio."""

    codigo = "ERR_PARAMETRO_FALTANTE"


class OperacionNoPermitidaError(SoftwareFJError):
    """La operación no es válida para el estado actual del objeto o del sistema."""

    codigo = "ERR_OPERACION_NO_PERMITIDA"


class EntidadNoEncontradaError(SoftwareFJError):
    """No existe un cliente, servicio o reserva con el identificador indicado."""

    codigo = "ERR_NO_ENCONTRADO"


class ServicioNoDisponibleError(SoftwareFJError):
    """El servicio existe pero está deshabilitado temporalmente."""

    codigo = "ERR_SERVICIO_NO_DISPONIBLE"


class CalculoError(SoftwareFJError):
    """Un cálculo de costos dio un resultado inconsistente o con valores fuera de rango."""

    codigo = "ERR_CALCULO"


class ReservaError(SoftwareFJError):
    """Una reserva no pudo crearse, confirmarse o procesarse."""

    codigo = "ERR_RESERVA"
