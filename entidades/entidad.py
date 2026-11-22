"""Clase abstracta base para todas las entidades del sistema."""
from abc import ABC, abstractmethod

class Entidad(ABC):
    """Representa entidades generales del sistema."""

    def __init__(self, identificador):
        if not identificador:
            raise ValueError("El identificador es obligatorio.")
        self._id = identificador

    @property
    def id(self):
        return self._id

    @abstractmethod
    def describir(self):
        """Toda entidad debe poder describirse."""
        pass