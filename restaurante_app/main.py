# restaurante_app/main.py

# Importamos las clases desde nuestros módulos creados
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def ejecutar_sistema():
    print("=== SISTEMA DE GESTIÓN DE RESTAURANTE ===\n")
    
    # 1. Crear la instancia del servicio restaurante
    mi_restaurante = Restaurante("Sabores Amazónicos")
    
    print("\n--- Registrando Componentes ---")
    # 2. Crear objetos de tipo Producto e introducirlos al sistema
    p1 = Producto("Maito de Pescado", 8.50)
    p2 = Producto("Chicha de Chonta", 1.50)
    p3 = Producto("Guayusa Helada", 1.20)
    
    mi_restaurante.agregar_producto(p1)
    mi_restaurante.agregar_producto(p2)
    mi_restaurante.agregar_producto(p3)
    
    # 3. Crear objetos de tipo Cliente e introducirlos al sistema
    c1 = Cliente("Yamileth García", "1234567890")
    c2 = Cliente("Carlos Andrade", "0987654321")
    
    mi_restaurante.registrar_cliente(c1)
    mi_restaurante.registrar_cliente(c2)
    
    # 4. Mostrar la información registrada en la consola
    mi_restaurante.mostrar_menu()
    mi_restaurante.mostrar_clientes()

if __name__ == "__main__":
    ejecutar_sistema()