class Mascota:
    # Cada mascota conserva sus propios datos.
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print("\n--- Ficha de la mascota ---")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad (años): {self.edad}")

    def hacer_sonido(self):
        # La clase decide qué sonido corresponde a cada especie.
        especie = self.especie.lower()
        if especie in ("perro", "perra", "canino"):
            print("Sonido: ¡Guau!")
        elif especie in ("gato", "gata", "felino"):
            print("Sonido: ¡Miau!")
        elif especie in ("ave", "pájaro", "pajaro", "canario"):
            print("Sonido: ¡Pío, pío!")
        else:
            print("Sonido no registrado para esta especie.")
