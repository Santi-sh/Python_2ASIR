#📝 Actividad evaluable avanzada – b2_10_2_enumerate_avanzado.py
#Objetivo

#Recorrer varias listas de estudiantes y sus notas usando enumerate(), calcular promedios y asignar calificaciones, mostrando todo en un reporte completo con índices.
#Enunciado

#    Se tienen tres listas:

#estudiantes = ["Ana", "Luis", "Marta", "Carlos"]
#notas_matematicas = [8, 7, 9, 6]
#notas_fisica = [9, 6, 10, 7]
#notas_quimica = [7, 8, 9, 5]

#    Recorre las listas simultáneamente usando enumerate() y zip().
#        El índice debe empezar en 1.

#   Para cada estudiante, calcula:

#       Promedio de sus notas.

#       Calificación final según el promedio:
#            "Aprobado" si promedio ≥ 6.5
#           "En recuperación" si promedio ≥ 5 y < 6.5
#           "Reprobado" si promedio < 5

#   Muestra un reporte en pantalla con el índice, nombre del estudiante, notas, promedio y calificación final.

#Ejemplo de salida esperada

#1 Ana - Matemáticas: 8, Física: 9, Química: 7, Promedio: 8.0, Estado: Aprobado
#2 Luis - Matemáticas: 7, Física: 6, Química: 8, Promedio: 7.0, Estado: Aprobado
#3 Marta - Matemáticas: 9, Física: 10, Química: 9, Promedio: 9.33, Estado: Aprobado
#4 Carlos - Matemáticas: 6, Física: 7, Química: 5, Promedio: 6.0, Estado: En recuperación

#Puntos clave para resolver la actividad

#    Usar zip(notas_matematicas, notas_fisica, notas_quimica) para combinar las notas.
#    Usar enumerate(..., start=1) para tener el índice visible en el reporte.
#    Calcular promedio usando (matematicas + fisica + quimica)/3.
#    Determinar el estado usando if...elif...else.
#    Mostrar toda la información de manera legible, con índice al inicio.




# Listas de entrada con los nombres y las calificaciones por asignatura
estudiantes = ["Ana", "Luis", "Marta", "Carlos"]
notas_matematicas = [8, 7, 9, 6]
notas_fisica = [9, 6, 10, 7]
notas_quimica = [7, 8, 9, 5]

# 1. Combinamos las 4 listas con zip() y numeramos desde 1 con enumerate(..., start=1)
for indice, (nombre, mat, fis, qui) in enumerate(
    zip(estudiantes, notas_matematicas, notas_fisica, notas_quimica),
    start=1,
):
    # 2. Calculamos el promedio de las 3 asignaturas y redondeamos a 2 decimales
    promedio = round((mat + fis + qui) / 3, 2)

    # 3. Determinamos el estado académico según el promedio
    if promedio >= 6.5:
        estado = "Aprobado"
    elif promedio >= 5:
        estado = "En recuperación"
    else:
        estado = "Reprobado"

    # 4. Imprimimos el reporte con el índice al inicio y el formato solicitado
    print(
        f"{indice} {nombre} - Matemáticas: {mat}, Física: {fis}, "
        f"Química: {qui}, Promedio: {promedio}, Estado: {estado}"
    )