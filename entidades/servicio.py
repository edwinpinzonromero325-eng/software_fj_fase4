"""Clase abstracta Servicio."""
from abc import ABC, abstractmethod
from entidades.entidad import Entidad

class ServicioNoDisponibleError(Exception):
    pass

class ParametroFaltanteError(Exception):
    pass

class Servicio(Entidad, ABC):
    def __init__(self, identificador, nombre, costo_base, disponible=True):
        super().__init__(identificador)
        if costo_base < 0:
            raise ServicioNoDisponibleError("El costo base no puede ser negativo.")
        self._nombre = nombre
        self._costo_base = costo_base
        self._disponible = disponible

    @property
    def nombre(self):
        return self._nombre

    @property
    def costo_base(self):
        return self._costo_base

    @property
    def disponible(self):
        return self._disponible

    @disponible.setter
    def disponible(self, valor):
        self._disponible = bool(valor)

    @abstractmethod
    def calcular_costo(self, duracion, *args, **kwargs):
        pass

    @abstractmethod
    def describir(self):
        pass

    def validar_parametros(self, duracion):
        if duracion is None:
            raise ParametroFaltanteError("La duración es obligatoria.")
        if duracion <= 0:
            raise ServicioNoDisponibleError(f"Duración inválida: {duracion}. Debe ser mayor a cero.")
        if not self._disponible:
            raise ServicioNoDisponibleError(f"El servicio '{self._nombre}' no está disponible.")

    def __str__(self):
        return self.describir()