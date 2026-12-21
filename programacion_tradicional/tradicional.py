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
    return nombre, especie, int(edad)


# La función recibe los tres datos por separado.
def mostrar_informacion(nombre, especie, edad):
    print("\n--- Ficha de la mascota ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad (años): {edad}")


if __name__ == "__main__":
    # Cada ficha se muestra antes de registrar la siguiente.
    for numero in range(1, 3):
        print(f"\nRegistro de mascota {numero}")
        nombre, especie, edad = registrar_mascota()
        mostrar_informacion(nombre, especie, edad)
