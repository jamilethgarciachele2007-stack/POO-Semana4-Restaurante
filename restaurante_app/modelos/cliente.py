# restaurante_app/modelos/cliente.py

class Cliente:
    def __init__(self, nombre, cedula):
        """Constructor para inicializar los datos del cliente."""
        self.nombre = nombre
        self.cedula = cedula

    def __str__(self):
        """Retorna una representación en texto del cliente."""
        return f"Cliente: {self.nombre} (C.I.: {self.cedula})"