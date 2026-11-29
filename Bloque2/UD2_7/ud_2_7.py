#📝 Reto a entregar — agenda.py

#    Crea un diccionario vacío llamado agenda.

#    Pide al usuario que introduzca 3 contactos (nombre y teléfono).
#        El nombre será la clave.
#        El teléfono será el valor.

#    Muestra la agenda completa usando un bucle.

#    Permite al usuario buscar un contacto por nombre:
#        Si existe, muestra el teléfono.
#        Si no existe, muestra "Contacto no encontrado".

#    Añade un docstring explicando qué hace el programa.


#Programa de agenda telefónica básica para guardar 3 contactos y buscar por nombre.

# 1. Creamos el diccionario vacío para la agenda
agenda = {}

# 2. Pedimos 3 contactos (nombre como clave y teléfono como valor)
for _ in range(3):
    nombre = input("Introduce nombre: ")
    telefono = input("Introduce teléfono: ")
    agenda[nombre] = telefono

# 3. Mostramos la agenda completa recorriendo sus pares clave-valor
print("\nAgenda completa:")
for nombre, telefono in agenda.items():
    print(f"{nombre} : {telefono}")

# 4. Buscamos un contacto por nombre y mostramos su teléfono o el mensaje de error
buscar = input("\nBuscar contacto: ")
if buscar in agenda:
    print("Teléfono:", agenda[buscar])
else:
    print("Contacto no encontrado")