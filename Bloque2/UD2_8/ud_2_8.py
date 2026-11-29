#📝 Reto a entregar — analisis_numeros.py

#Crea un programa que:

#    Genere una lista de 20 números enteros (pueden ser introducidos manualmente o generados con range).

#    Obtenga mediante comprensiones de listas:
#        Una lista con los cuadrados de todos los números.
#        Una lista con solo los números pares.
#        Una lista con los números mayores que 10.

#    Cree un diccionario que relacione cada número con su doble.

#    Muestre en pantalla todos los resultados.

#    Incluya un docstring explicando qué hace el programa.


# Programa que analiza 20 números usando comprensiones de listas y de diccionario.

# 1. Generamos una lista con 20 números enteros (del 1 al 20)
numeros = list(range(1, 21))

# 2. Comprensiones de listas para cuadrados, pares y mayores que 10
cuadrados = [n ** 2 for n in numeros]
pares = [n for n in numeros if n % 2 == 0]
mayores_diez = [n for n in numeros if n > 10]

# 3. Comprensión de diccionario que asocia cada número con su doble
dobles = {n: n * 2 for n in numeros}

# 4. Mostramos todos los resultados en pantalla
print("Números:", numeros)
print("Cuadrados:", cuadrados)
print("Pares:", pares)
print("Mayores que 10:", mayores_diez)
print("Dobles:", dobles)