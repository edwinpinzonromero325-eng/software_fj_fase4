import logging
from entidades.cliente import Cliente
from entidades.servicio import Servicio

class ReservaInvalidaError(Exception):
    pass

class Reserva:
    ESTADOS = ("PENDIENTE", "CONFIRMADA", "CANCELADA", "PROCESADA")

    def __init__(self, identificador, cliente, servicio, duracion):
        if not isinstance(cliente, Cliente):
            raise ReservaInvalidaError("El cliente no es válido.")
        if not isinstance(servicio, Servicio):
            raise ReservaInvalidaError("El servicio no es válido.")
        self.id = identificador
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "PENDIENTE"
        self.costo_final = None

    def confirmar(self):
        if self.estado != "PENDIENTE":
            raise ReservaInvalidaError(f"No se puede confirmar una reserva en estado {self.estado}.")
        self.estado = "CONFIRMADA"
        logging.info(f"Reserva {self.id} confirmada para {self.cliente.nombre}.")

    def cancelar(self):
        if self.estado in ("CANCELADA", "PROCESADA"):
            raise ReservaInvalidaError(f"No se puede cancelar una reserva en estado {self.estado}.")
        self.estado = "CANCELADA"
        logging.warning(f"Reserva {self.id} cancelada.")

    def procesar(self, **kwargs):
        if self.estado != "CONFIRMADA":
            raise ReservaInvalidaError(f"Solo se procesan reservas CONFIRMADAS. Estado actual: {self.estado}.")
        try:
            self.costo_final = self.servicio.calcular_costo(self.duracion, **kwargs)
        except Exception as e:
            raise ReservaInvalidaError(f"Error al procesar reserva {self.id}.") from e
        else:
            self.estado = "PROCESADA"
            logging.info(f"Reserva {self.id} procesada. Costo final: {self.costo_final}")
            return self.costo_final

    def __str__(self):
        return f"Reserva[{self.id}] {self.cliente.nombre} - {self.servicio.nombre} - {self.duracion}h - Estado: {self.estado} - Costo: {self.costo_final}"