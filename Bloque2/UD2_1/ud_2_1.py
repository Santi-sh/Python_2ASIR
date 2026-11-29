#💡 Reto a entregar — menu_principal.py
#   Crea un script con una función mostrar_menu().
#   La función debe mostrar un menú con al menos 3 opciones (ejemplo: “1. Jugar”, “2. Configuración”, “3. Salir”).
#   Añade un docstring explicando qué hace la función.
#   Desde el programa principal, llama a mostrar_menu() dos veces (simulando que el menú aparece de nuevo).
#   Asegúrate de seguir las normas de estilo PEP 8.

# Definimos la función que muestra el menú principal en pantalla
def mostrar_menu():
    """Muestra un menú principal con tres opciones disponibles."""
    print("1. Jugar")
    print("2. Configuración")
    print("3. Salir")

# Programa principal: llamamos dos veces a la función para reutilizarla
mostrar_menu()
mostrar_menu()