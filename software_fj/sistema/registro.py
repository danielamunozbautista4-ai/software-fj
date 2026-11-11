"""Registro de eventos y errores en archivo de log.

El archivo se usa únicamente para registrar eventos y errores; la información
del negocio vive en objetos y listas (no hay base de datos).
"""
import logging
import os
import sys

DIRECTORIO_LOGS = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "logs"
)
ARCHIVO_LOG = os.path.join(DIRECTORIO_LOGS, "eventos_y_errores.log")
NOMBRE_LOGGER = "software_fj"


def obtener_logger() -> logging.Logger:
    """Devuelve el logger del sistema y lo configura solo la primera vez."""
    logger = logging.getLogger(NOMBRE_LOGGER)
    if logger.handlers:
        return logger

    formato = logging.Formatter("%(asctime)s | %(levelname)-8s | %(message)s")
    logger.setLevel(logging.DEBUG)
    logger.propagate = False

    try:
        os.makedirs(DIRECTORIO_LOGS, exist_ok=True)
        manejador = logging.FileHandler(ARCHIVO_LOG, encoding="utf-8")
        origen = ARCHIVO_LOG
    except OSError as error:
        # Plan B: si no se puede escribir el archivo, el registro va a la consola.
        manejador = logging.StreamHandler(sys.stderr)
        origen = f"consola (no se pudo abrir el archivo: {error})"

    manejador.setFormatter(formato)
    logger.addHandler(manejador)
    logger.info("Registro iniciado en: %s", origen)
    return logger
