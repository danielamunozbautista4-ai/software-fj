"""Clase abstracta base de todas las entidades del sistema."""
from abc import ABC, abstractmethod

from sistema.excepciones import ParametroFaltanteError


class EntidadBase(ABC):
    """Abstracción general: todo objeto del negocio tiene un identificador único.

    No se puede instanciar directamente; las clases concretas deben implementar
    el método abstracto `resumen`.
    """

    def __init__(self, identificador):
        if identificador is None or not str(identificador).strip():
            raise ParametroFaltanteError("el identificador es obligatorio")
        self._identificador = str(identificador).strip().upper()

    @property
    def identificador(self) -> str:
        """Identificador en mayúsculas, de solo lectura."""
        return self._identificador

    @abstractmethod
    def resumen(self) -> str:
        """Descripción corta de la entidad (cada subclase la implementa)."""

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self._identificador})"
