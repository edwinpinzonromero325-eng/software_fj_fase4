from entidades.servicio import Servicio

class ReservaSala(Servicio):
    def __init__(self, identificador, nombre, costo_base, capacidad, disponible=True):
        super().__init__(identificador, nombre, costo_base, disponible)
        self.capacidad = capacidad

    def calcular_costo(self, duracion, impuesto=0.0, descuento=0.0):
        self.validar_parametros(duracion)
        costo = self.costo_base * duracion
        costo += costo * impuesto
        costo -= costo * descuento
        return round(costo, 2)

    def describir(self):
        return f"ReservaSala[{self.id}] '{self.nombre}' - Cap: {self.capacidad} - Costo base: {self.costo_base}"