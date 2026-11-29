
#📝 Actividad evaluable avanzada – b2_9_2_zip_avanzado.py

#Objetivo
#Combinar listas y diccionarios usando zip() para generar un reporte completo de estudiantes y sus notas, incluyendo promedio y resultado final.
#Enunciado

#    Se tienen cuatro listas:

#estudiantes = ["Ana", "Luis", "Marta", "Carlos"]
#notas_matematicas = [8, 7, 9, 6]
#notas_fisica = [9, 6, 10, 7]
#notas_quimica = [7, 8, 9, 5]

#   Crear un diccionario vacío llamado resultado_final.

#   Usar zip() para recorrer todas las listas al mismo tiempo y calcular:

#        Promedio de cada estudiante.

#        Estado final:
#            "Aprobado" si promedio ≥ 6.5
#            "En recuperación" si promedio ≥ 5 y < 6.5
#           "Reprobado" si promedio < 5

#    Guardar en el diccionario resultado_final de esta forma:

# Clave: nombre del estudiante
# Valor: diccionario con notas, promedio y estado

#Por ejemplo:

#{
    #  "Ana": {"Matemáticas": 8, "Física": 9, "Química": 7, "Promedio": 8.0, "Estado": "Aprobado"},
    #  "Luis": {...},
    #  ...
#}

#    Imprimir un reporte ordenado usando for y zip():

#Ana - Matemáticas: 8, Física: 9, Química: 7, Promedio: 8.0, Estado: Aprobado
#Luis - Matemáticas: 7, Física: 6, Química: 8, Promedio: 7.0, Estado: Aprobado
#Marta - Matemáticas: 9, Física: 10, Química: 9, Promedio: 9.33, Estado: Aprobado
#Carlos - Matemáticas: 6, Física: 7, Química: 5, Promedio: 6.0, Estado: En recuperación

#Puntos clave para resolver la actividad

#    Usar zip(estudiantes, notas_matematicas, notas_fisica, notas_quimica) para recorrer todas las listas al mismo tiempo.
#    Calcular el promedio sumando las notas y dividiendo entre la cantidad de materias.
#    Determinar el estado usando if...elif...else.
#    Guardar toda la información en un diccionario anidado.
#    Mostrar el reporte final usando otro for para iterar sobre resultado_final.items().




# Listas de entrada con los nombres y las calificaciones por asignatura
estudiantes = ["Ana", "Luis", "Marta", "Carlos"]
notas_matematicas = [8, 7, 9, 6]
notas_fisica = [9, 6, 10, 7]
notas_quimica = [7, 8, 9, 5]

# 1. Creamos el diccionario vacío que almacenará el resumen por estudiante
resultado_final = {}

# 2. Recorremos las cuatro listas en paralelo usando zip()
for nombre, mat, fis, qui in zip(
    estudiantes, notas_matematicas, notas_fisica, notas_quimica
):
    # Calculamos el promedio de las tres asignaturas redondeado a 2 decimales
    promedio = round((mat + fis + qui) / 3, 2)

    # Determinamos el estado según el promedio
    if promedio >= 6.5:
        estado = "Aprobado"
    elif promedio >= 5:
        estado = "En recuperación"
    else:
        estado = "Reprobado"

    # 3. Guardamos los datos del estudiante en un diccionario anidado
    resultado_final[nombre] = {
        "Matemáticas": mat,
        "Física": fis,
        "Química": qui,
        "Promedio": promedio,
        "Estado": estado,
    }

# 4. Recorremos resultado_final.items() para imprimir el reporte ordenado
for nombre, datos in resultado_final.items():
    print(
        f"{nombre} - Matemáticas: {datos['Matemáticas']}, "
        f"Física: {datos['Física']}, Química: {datos['Química']}, "
        f"Promedio: {datos['Promedio']}, Estado: {datos['Estado']}"
    )