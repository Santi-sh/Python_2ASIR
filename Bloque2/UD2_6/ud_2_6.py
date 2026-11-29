#📝 Reto a entregar — informacion_persona.py

#    Crea una tupla llamada persona con los siguientes datos: nombre, edad, ciudad.
#    Desempaqueta la tupla en tres variables (nombre, edad, ciudad).
#    Muestra en pantalla un mensaje con la información.
#    Añade un docstring al inicio del programa explicando qué hace.


# Programa que almacena datos de una persona en una tupla, los desempaqueta y los muestra.

# 1. Creamos la tupla con nombre, edad y ciudad
persona = ("Ana", 25, "Madrid")

# 2. Desempaquetamos los elementos de la tupla en tres variables
nombre, edad, ciudad = persona

# 3. Mostramos la información desempaquetada en pantalla
print(f"Nombre: {nombre}")
print(f"Edad: {edad}")
print(f"Ciudad: {ciudad}")