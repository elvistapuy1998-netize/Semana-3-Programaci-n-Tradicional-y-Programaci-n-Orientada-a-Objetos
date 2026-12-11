from mascota import Mascota

def main():
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS (POO) ===\n")

    # Creación de al menos dos objetos de la clase Mascota
    mascota1 = Mascota(nombre="Max", especie="Perro", edad=3)
    mascota2 = Mascota(nombre="Luna", especie="Gato", edad=2)
    mascota3 = Mascota(nombre="Paco", especie="Loro", edad=5)

    lista_mascotas = [mascota1, mascota2, mascota3]

    # Ejecución de los métodos definidos para cada objeto
    for mascota in lista_mascotas:
        print("-" * 35)
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
    print("-" * 35)

if __name__ == "__main__":
    main()