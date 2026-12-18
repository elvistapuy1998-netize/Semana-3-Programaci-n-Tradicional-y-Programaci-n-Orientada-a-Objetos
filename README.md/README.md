# Sistema de Gestión de Mascotas en Python

**Estudiante:** [ELVIS RONI TAPUY CHIMBO]

## Descripción de los Programas Desarrollados

Este repositorio contiene dos implementaciones en Python para resolver el problema de registrar y visualizar la información básica de mascotas (nombre, especie y edad):

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):** 
   Resuelve el problema mediante el paradigma estructurado, haciendo uso de variables, listas, diccionarios y funciones independientes (`registrar_mascota`, `mostrar_mascotas`, `menu`) para capturar los datos por teclado y mostrarlos en consola.

2. **Programación Orientada a Objetos (`programacion_poo/`):** 
   Divide la solución en dos archivos (`mascota.py` y `main.py`). Modela el concepto de una mascota mediante la clase `Mascota`, encapsulando sus atributos (`nombre`, `especie`, `edad`) y comportamientos (`mostrar_informacion()`, `hacer_sonido()`), permitiendo instanciar múltiples objetos independientes.

## Reflexión: Diferencias entre Programación Tradicional y POO

* **Organización y Estructura:** En la programación tradicional, los datos (listas/diccionarios) y las funciones que los manipulan están separados; a medida que el programa crece, mantener el control de qué función modifica qué variable se vuelve complejo. En la POO, los datos (atributos) y las acciones (métodos) están agrupados dentro de una misma entidad (la clase), logrando un código más modular y limpio.
* **Reutilización y Escalabilidad:** Mientras que en el enfoque tradicional agregar nuevas características implica modificar múltiples funciones y estructuras de datos manualmente, en POO basta con crear nuevas instancias (objetos) de la clase `Mascota` o extenderla mediante herencia, facilitando el mantenimiento y la escalabilidad del software.
* **Abstracción:** La POO permite representar entidades del mundo real de forma más natural e intuitiva, ocultando los detalles internos de implementación dentro de los métodos del objeto.