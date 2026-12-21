from mascota import Mascota


# Se pide de nuevo el dato si el usuario deja el campo vacío.
def leer_texto(mensaje):
    texto = input(mensaje).strip()
    while not texto:
        texto = input("Campo obligatorio. " + mensaje).strip()
    return texto


def registrar_mascota():
    nombre = leer_texto("Nombre: ")
    especie = leer_texto("Especie: ")
    edad = input("Edad en años cumplidos: ").strip()
    while not edad.isdecimal():
        edad = input("Ingrese un entero igual o mayor que cero: ").strip()
    return Mascota(nombre, especie, int(edad))


if __name__ == "__main__":
    # Cada llamada crea un objeto distinto de la misma clase.
    print("Registro de mascota 1")
    mascota1 = registrar_mascota()
    print("\nRegistro de mascota 2")
    mascota2 = registrar_mascota()

    for mascota in (mascota1, mascota2):
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
