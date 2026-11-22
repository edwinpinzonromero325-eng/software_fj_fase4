from entidades.servicio import Servicio

class Asesoria(Servicio):
    def __init__(self, identificador, nombre, costo_base, area, disponible=True):
        super().__init__(identificador, nombre, costo_base, disponible)
        self.area = area

    def calcular_costo(self, duracion, impuesto=0.0, descuento=0.0, recargo_urgencia=0.0):
        self.validar_parametros(duracion)
        costo = self.costo_base * duracion
        costo += costo * impuesto
        costo -= costo * descuento
        costo += recargo_urgencia
        return round(costo, 2)

    def describir(self):
        return f"Asesoria[{self.id}] '{self.nombre}' - Área: {self.area} - Costo base: {self.costo_base}"