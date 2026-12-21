# Gestión de mascotas en Python

**Estudiante:** Diego Armando Guapi Naula 
**Universidad Estatal Amazónica · Tecnologías de la Información**  
**Programación Orientada a Objetos · Semana 3**

## ¿Qué hacen los programas?

Ambas versiones solicitan por teclado el nombre, la especie y la edad de dos mascotas. La edad se expresa en años cumplidos, por lo que se puede ingresar 0 para una mascota menor de un año. Si un campo queda vacío o la edad es inválida, el programa vuelve a pedir ese dato.

- **Programación tradicional.** En `programacion_tradicional/tradicional.py`, la función `registrar_mascota()` devuelve los tres valores y `mostrar_informacion()` los recibe como parámetros para imprimir la ficha.
- **Programación orientada a objetos.** En `programacion_poo/mascota.py` se define la clase `Mascota`. En `programacion_poo/main.py` se crean dos objetos y se llama a sus métodos `mostrar_informacion()` y `hacer_sonido()`. Si la especie no tiene un sonido definido, se muestra un aviso.

## Ejecución

Abra la carpeta del proyecto en Visual Studio Code y ejecute en la terminal uno de estos comandos con Python 3.6 o posterior.

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

Si su equipo utiliza el comando `python3`, sustituya `python` por `python3`. No se necesitan bibliotecas externas.

Para comparar las versiones, ingrese Luna, perro y 3 en el primer registro, luego Milo, gato y 1 en el segundo. Presione Enter después de cada dato. Ambas versiones muestran las dos fichas y la segunda añade «¡Guau!» para Luna y «¡Miau!» para Milo.

## Reflexión personal

Al escribir la primera versión me resultó sencillo seguir el orden de las funciones. Primero ingresé los datos de Luna y enseguida pude ver su ficha. Al registrar a Milo reutilicé las mismas variables, así que para volver a mostrar la información de Luna habría tenido que guardarla por separado.

Con la segunda versión entendí mejor la diferencia entre una clase y un objeto. La clase Mascota define qué datos y acciones tienen en común las mascotas, mientras que cada objeto conserva su propia información. Por eso pude registrar a Milo antes de mostrar la ficha de Luna. También comprendí la abstracción con el método `hacer_sonido()`, porque desde el programa principal solo tengo que llamar al método y la clase se encarga de elegir el sonido. Si quisiera agregar otra especie con su sonido, sabría exactamente dónde hacer el cambio.
