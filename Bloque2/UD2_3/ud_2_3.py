#📝 Reto a entregar — calculadora.py

#Crea un script que contenga 4 funciones separadas:

#    sumar(a, b) → devuelve la suma.
#    restar(a, b) → devuelve la resta.
#    multiplicar(a, b) → devuelve la multiplicación.
#    dividir(a, b) → devuelve la división (controlando la división por cero).

#El programa principal debe:

#    Pedir dos números al usuario.
#    Llamar a cada función y mostrar los resultados.
#    Incluir un docstring explicativo en cada función.
#    Cumplir las normas de estilo PEP 8.


# Definimos las cuatro operaciones matemáticas con su docstring y valor de retorno

# Devuelve la suma de dos números.
def sumar(a, b):
    return a + b

# Devuelve la resta entre el primer número y el segundo.
def restar(a, b):
    return a - b

# Devuelve el producto de dos números."""
def multiplicar(a, b):
    return a * b

# Devuelve la división entre a y b, controlando la división por cero.
def dividir(a, b):
    # Comprobamos si el divisor es cero para evitar ZeroDivisionError
    if b == 0:
        return "Error: no se puede dividir entre cero"
    return a / b


# Programa principal: pedimos los dos números al usuario
num1 = float(input("Introduce el primer número: "))
num2 = float(input("Introduce el segundo número: "))

# Printeamos cada función y mostramos su resultado
print("Suma:", sumar(num1, num2))
print("Resta:", restar(num1, num2))
print("Multiplicación:", multiplicar(num1, num2))
print("División:", dividir(num1, num2))