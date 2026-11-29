#📝 Actividad evaluable – b2_10_1_enumerate.py

#    Lista de nombres:

#nombres = ["Ana", "Luis", "Marta", "Carlos"]

#    Recorre la lista usando enumerate() y muestra el índice y el nombre.
#    Convierte el resultado en lista de tuplas y muéstralo.

#👉 Salida esperada:

#0 Ana
#1 Luis
#2 Marta
#3 Carlos
#[(0, 'Ana'), (1, 'Luis'), (2, 'Marta'), (3, 'Carlos')]


# Lista de nombres de entrada
nombres = ["Ana", "Luis", "Marta", "Carlos"]

# Recorremos la lista con enumerate() para obtener índice y nombre en cada vuelta
for indice, nombre in enumerate(nombres):
    print(indice, nombre)

# Convertimos el iterador de enumerate() en una lista de tuplas y lo imprimimos
lista_tuplas = list(enumerate(nombres))
print(lista_tuplas)