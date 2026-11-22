from entidades.servicio import Servicio

class AlquilerEquipo(Servicio):
    def __init__(self, identificador, nombre, costo_base, tipo_equipo, disponible=True):
        super().__init__(identificador, nombre, costo_base, disponible)
        self.tipo_equipo = tipo_equipo

    def calcular_costo(self, duracion, impuesto=0.0, descuento=0.0, seguro=0.0):
        self.validar_parametros(duracion)
        costo = self.costo_base * duracion
        costo += costo * impuesto
        costo -= costo * descuento
        costo += seguro
        return round(costo, 2)

    def describir(self):
        return f"AlquilerEquipo[{self.id}] '{self.nombre}' - Tipo: {self.tipo_equipo} - Costo base: {self.costo_base}"