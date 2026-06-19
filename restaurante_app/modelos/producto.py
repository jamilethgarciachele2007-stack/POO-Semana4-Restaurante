# restaurante_app/modelos/producto.py

class Producto:
    def __init__(self, nombre, precio):
        """Constructor para inicializar las propiedades del producto."""
        self.nombre = nombre
        self.precio = precio

    def __str__(self):
        """Retorna una representación en texto del producto."""
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f}"