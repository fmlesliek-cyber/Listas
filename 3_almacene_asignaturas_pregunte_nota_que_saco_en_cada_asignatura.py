
"""
3-Escribir un programa que almacene las asignaturas de un curso
(por ejemplo Matemáticas, Física, Química, Historia y Lengua) en una lista,
pregunte al usuario la nota que ha sacado en cada asignatura, y después las muestre por
pantalla con el mensaje En has sacado donde es cada una des las asignaturas de la lista y 
cada una de las correspondientes notas introducidas por el usuario.
"""
# Almacenar las asignaturas en una lista
asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua", "Biología", "Educación Física", "Arte", "Música", "Informática", "Geografía", "Literatura", "Idiomas", "Naturales", "Economía"]
notas = []

# Preguntar la nota en cada asignatura
for asignatura in asignaturas:
    nota = float(input(f"Ingrese la nota en {asignatura}: "))
    notas.append(nota)

# Mostrar las notas
for i in range(len(asignaturas)):
    print(f"En {asignaturas[i]} has sacado {notas[i]}.")
