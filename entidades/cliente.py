"""Clase Cliente con encapsulación y validaciones."""
from entidades.entidad import Entidad

class ClienteInvalidoError(Exception):
    """Datos del cliente inválidos."""
    pass

class Cliente(Entidad):
    def __init__(self, identificador, nombre, email, telefono):
        super().__init__(identificador)
        self._nombre = None
        self._email = None
        self._telefono = None
        self.nombre = nombre
        self.email = email
        self.telefono = telefono

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor or not isinstance(valor, str) or len(valor.strip()) < 3:
            raise ClienteInvalidoError(f"Nombre inválido: '{valor}'.")
        self._nombre = valor.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        if not valor or '@' not in valor or '.' not in valor.split('@')[-1]:
            raise ClienteInvalidoError(f"Email inválido: '{valor}'.")
        self._email = valor.strip().lower()

    @property
    def telefono(self):
        return self._telefono

    @telefono.setter
    def telefono(self, valor):
        if not valor or not str(valor).isdigit() or len(str(valor)) < 7:
            raise ClienteInvalidoError(f"Teléfono inválido: '{valor}'.")
        self._telefono = str(valor)

    def describir(self):
        return f"Cliente[{self.id}] {self.nombre} - {self.email} - Tel: {self.telefono}"

    def __str__(self):
        return self.describir()