

"""
4-Escribir un programa que pregunte al usuario los números ganadores de 
la lotería primitiva, los almacene en una lista y los muestre por pantalla 
ordenados de menor a mayor.
"""

# Inicializar una lista para los números ganadores
numeros_ganadores = []

# Preguntar al usuario los números ganadores
cantidad_numeros = int(input("¿Cuántos números ganadores desea ingresar? "))
for i in range(cantidad_numeros):
    numero = int(input(f"Ingrese el número ganador {i + 1}: "))
    numeros_ganadores.append(numero)

# Ordenar la lista de números
numeros_ganadores.sort()

# Mostrar los números ordenados
print("Números ganadores ordenados:")
print(numeros_ganadores)
