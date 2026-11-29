#📝 Actividad avanzada – b2_11_2_iteradores_mejorado.py
#Objetivo

#Practicar iteradores manuales y procesamiento de datos, mostrando un reporte completo y ordenado de estudiantes, con nota promedio, estado y control de iteradores.
#Enunciado

#   Tenemos un diccionario con estudiantes y sus notas en tres materias:

#estudiantes = {
#   "Ana": [8, 7, 9],
#   "Luis": [7, 6, 8],
#   "Marta": [9, 10, 9],
#   "Carlos": [6, 7, 5],
#   "Laura": [10, 9, 10]
#}

#    Crea un iterador sobre las claves del diccionario.

#    Recorre el iterador usando next() dentro de un while True.

#    Para cada estudiante:

#        Calcula el promedio de sus notas.

#        Determina el estado:
#            "Aprobado" si promedio ≥ 6.5
#            "En recuperación" si promedio ≥ 5 y < 6.5
#            "Reprobado" si promedio < 5

#    Imprime un reporte claro y ordenado:

#Ana - Notas: [8, 7, 9], Promedio: 8.0, Estado: Aprobado
#Luis - Notas: [7, 6, 8], Promedio: 7.0, Estado: Aprobado
#Marta - Notas: [9, 10, 9], Promedio: 9.33, Estado: Aprobado
#Carlos - Notas: [6, 7, 5], Promedio: 6.0, Estado: En recuperación
#Laura - Notas: [10, 9, 10], Promedio: 9.67, Estado: Aprobado



# Diccionario principal: cada clave es el nombre del estudiante y su valor es la lista de notas
estudiantes = {
    "Ana": [8, 7, 9],
    "Luis": [7, 6, 8],
    "Marta": [9, 10, 9],
    "Carlos": [6, 7, 5],
    "Laura": [10, 9, 10],
}

# 1. Creamos un iterador sobre las claves del diccionario (nombres de los estudiantes)
iterador_claves = iter(estudiantes)

# 2. Bucle infinito controlado manualmente mediante next() y StopIteration
while True:
    try:
        # Obtenemos la siguiente clave del diccionario
        nombre = next(iterador_claves)
    except StopIteration:
        # Cuando ya no hay más claves, next() lanza StopIteration y salimos del bucle
        break

    # 3. Accedemos a la lista de notas del estudiante actual usando su nombre como clave
    notas = estudiantes[nombre]

    # Calculamos el promedio (suma de notas / cantidad de notas) y redondeamos a 2 decimales
    promedio = round(sum(notas) / len(notas), 2)

    # Determinamos el estado académico según el promedio obtenido
    if promedio >= 6.5:
        estado = "Aprobado"
    elif promedio >= 5:
        estado = "En recuperación"
    else:
        estado = "Reprobado"

    # 4. Imprimimos la línea formateada del reporte para el estudiante actual
    print(f"{nombre} - Notas: {notas}, Promedio: {promedio}, Estado: {estado}")