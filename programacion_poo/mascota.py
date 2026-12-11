class Mascota:
    def __init__(self, nombre: str, especie: str, edad: int):
        # Atributos de la clase
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra de forma organizada los datos de la mascota."""
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")

    def hacer_sonido(self):
        """Abstrae el comportamiento del sonido según la especie."""
        especie_lower = self.especie.lower()
        if especie_lower == "perro":
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif especie_lower == "gato":
            print(f"{self.nombre} dice: ¡Miau!")
        elif especie_lower in ["ave", "pájaro", "loro"]:
            print(f"{self.nombre} dice: ¡Pío, pío!")
        else:
            print(f"{self.nombre} hace un sonido característico de su especie ({self.especie}).")