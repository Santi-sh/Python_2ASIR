#📝 Actividad evaluable - b2_9_1_zip.py

#    Crea tres listas:

#nombres = ["Ana", "Luis", "Marta"]
#notas_matematicas = [8, 7, 9]
#notas_fisica = [9, 6, 10]

#    Usa zip() para imprimir:

#Ana - Matemáticas: 8, Física: 9
#Luis - Matemáticas: 7, Física: 6
#Marta - Matemáticas: 9, Física: 10


# Definimos las tres listas con los nombres y las notas de cada asignatura
nombres = ["Ana", "Luis", "Marta"]
notas_matematicas = [8, 7, 9]
notas_fisica = [9, 6, 10]

# Recorremos las tres listas en paralelo usando zip() e imprimimos el formato pedido
for nombre, matematicas, fisica in zip(nombres, notas_matematicas, notas_fisica):
    print(f"{nombre} - Matemáticas: {matematicas}, Física: {fisica}")