class Restaurante:
    def __init__(self, nombre):
        """Inicializa el restaurante con listas vacías para gestionar los datos."""
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Añade un objeto Producto a la lista."""
        self.productos.append(producto)
        print(f"-> Producto '{producto.nombre}' registrado con éxito.")

    def registrar_cliente(self, cliente):
        """Añade un objeto Cliente a la lista."""
        self.clientes.append(cliente)
        print(f"-> Cliente '{cliente.nombre}' registrado con éxito.")

    def mostrar_menu(self):
        """Muestra en consola todos los productos disponibles."""
        print(f"\n--- MENÚ DE {self.nombre.upper()} ---")
        if not self.productos:
            print("No hay productos disponibles.")
        for prod in self.productos:
            print(prod)

    def mostrar_clientes(self):
        """Muestra en consola todos los clientes registrados."""
        print("\n--- CLIENTES REGISTRADOS ---")
        if not self.clientes:
            print("No hay clientes registrados.")
        for cli in self.clientes:
            print(cli)