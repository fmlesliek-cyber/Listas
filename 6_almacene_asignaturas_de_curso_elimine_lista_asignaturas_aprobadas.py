
"""
6-Escribir un programa que almacene las asignaturas de un curso
(por ejemplo Matemáticas, Física, Química, Historia y Lengua) en una lista,
pregunte al usuario la nota que ha sacado en cada asignatura y elimine de la lista 
las asignaturas aprobadas. Al final el programa debe mostrar por pantalla las asignaturas 
que el usuario tiene que repetir.
"""

# Almacenar las asignaturas en una lista
asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua", "Biología", "Educación Física", "Arte", "Música", "Informática", "Geografía", "Literatura", "Idiomas", "Naturales", "Economía"]

# Preguntar la nota en cada asignatura
for asignatura in asignaturas[:]:  # Usar una copia de la lista para evitar modificarla mientras iteramos
    nota = float(input(f"Ingrese la nota en {asignatura}: "))
    if nota >= 70:  # Si la nota es 6 o más, eliminar la asignatura de la lista
        asignaturas.remove(asignatura)

# Mostrar las asignaturas que se deben repetir
print("Asignaturas que debes repetir:")
for asignatura in asignaturas:
    print(asignatura)


