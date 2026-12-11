# Lista global para almacenar las mascotas registradas (como diccionarios)
mascotas = []

def registrar_mascota():
    print("\n--- Registro de Mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato, Ave): ")
    
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota (en años): "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente de nuevo.")
                continue
            break
        except ValueError:
            print("Por favor, ingrese un número entero válido para la edad.")

    # Guardamos los datos en un diccionario
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }
    mascotas.append(mascota)
    print(f"¡{nombre} ha sido registrado(a) con éxito!")

def mostrar_mascotas():
    print("\n--- Lista de Mascotas Registradas ---")
    if not mascotas:
        print("No hay mascotas registradas aún.")
        return

    for i, mascota in enumerate(mascotas, start=1):
        print(f"Mascota #{i}:")
        print(f"  - Nombre : {mascota['nombre']}")
        print(f"  - Especie: {mascota['especie']}")
        print(f"  - Edad   : {mascota['edad']} año(s)")
        print("-" * 30)

def menu():
    while True:
        print("\n=== SISTEMA DE GESTIÓN DE MASCOTAS (TRADICIONAL) ===")
        print("1. Registrar mascota")
        print("2. Mostrar mascotas")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_mascota()
        elif opcion == "2":
            mostrar_mascotas()
        elif opcion == "3":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    menu()