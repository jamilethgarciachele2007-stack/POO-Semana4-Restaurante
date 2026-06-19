# Sistema de Gestión de Restaurante (POO)

**Estudiante:** Jamileth García  
**Asignatura:** Programación Orientada a Objetos - Semana 4  
**Modalidad:** En Línea  

## Descripción del Sistema
Este es un proyecto básico en Python que simula la gestión interna de un restaurante. Permite almacenar platos o bebidas como productos y registrar clientes mediante el uso de la Programación Orientada a Objetos.

## Estructura del Proyecto
El código se encuentra organizado modularmente bajo la siguiente estructura de paquetes:
* `restaurante_app/modelos/`: Contiene las clases de datos esenciales (`Producto` y `Cliente`).
* `restaurante_app/servicios/`: Contiene la lógica del negocio dentro de la clase `Restaurante`.
* `restaurante_app/main.py`: Es el punto de arranque que coordina las importaciones y ejecuta el flujo.

## Reflexión sobre la Modularización y Separación de Responsabilidades
La modularización de software es fundamental porque nos permite dividir un sistema grande y complejo en partes más pequeñas, independientes y fáciles de manejar (módulos). Al separar las responsabilidades (dejando los datos en *modelos* y el control en *servicios*), logramos que el código sea limpio, reutilizable y ordenado. Si en el futuro necesitamos cambiar la estructura de un cliente o añadir una nueva función al restaurante, podemos hacerlo en su archivo específico sin riesgo de romper el resto de la aplicación.