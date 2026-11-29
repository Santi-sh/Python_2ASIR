# 📝 Reto a entregar — gestion_lista.py

# Crea un programa que:

#    Defina una lista vacía compras.
#    Pida al usuario 5 productos y los añada a la lista con append().
#    Muestre la lista completa.
#    Pida al usuario un producto a eliminar y lo quite con remove().
#    Muestre la lista ordenada alfabéticamente con sort().
#    Incluya un docstring explicando qué hace el programa.


# Programa para gestionar una lista de compras: añadir, eliminar y ordenar productos.

# 1. Creamos la lista vacía de compras
compras = []

# 2. Pedimos 5 productos al usuario y los añadimos con append()
for _ in range(5):
    producto = input("Introduce un producto: ")
    compras.append(producto)

# 3. Mostramos la lista completa tal como quedó tras añadir los productos
print("Lista completa:", compras)

# 4. Pedimos un producto a eliminar y lo quitamos con remove()
eliminar = input("Introduce el producto a eliminar: ")
compras.remove(eliminar)

# 5. Ordenamos la lista alfabéticamente con sort() y la mostramos
compras.sort()
print("Lista ordenada:", compras)