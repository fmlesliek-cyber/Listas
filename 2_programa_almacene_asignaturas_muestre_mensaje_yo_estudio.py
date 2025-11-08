
"""
2-Escribir un programa que almacene las asignaturas 
de un curso (por ejemplo Matemáticas, Física, Química, Historia y Lengua) 
en una lista y la muestre por pantalla el mensaje Yo estudio , donde es cada una 
de las asignaturas de la lista.
"""

# Almacenar las asignaturas en una lista
asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua", "Biología", "Educación Física", "Arte", "Música", "Informática", "Geografía", "Literatura", "Idiomas", "Naturales", "Economía"]

# Mostrar las asignaturas por pantalla
print("Asignaturas del curso:")
for asignatura in asignaturas:
    print(asignatura)

# Mostrar el mensaje "Yo estudio <asignatura>" por pantalla
for asignatura in asignaturas:
    print(f"Yo estudio {asignatura}")
    
    # Permitir al usuario añadir una nueva asignatura
nueva_asignatura = input("Introduce una nueva asignatura para añadir al curso: ")
asignaturas.append(nueva_asignatura)


print("Asignatura añadida correctamente.")

#que se quede añadida la asignatura aunque se cierre el programa
with open("asignaturas.txt", "w") as archivo:
    for asignatura in asignaturas:
        archivo.write(asignatura + "\n")
        
        #continuar añadiendo asignaturas hasta que el usuario decida salir
while True:
    nueva_asignatura = input("Introduce una nueva asignatura para añadir al curso (o escribe 'salir' para terminar): ")
    if nueva_asignatura.lower() == 'salir':
        break
    asignaturas.append(nueva_asignatura)
    with open("asignaturas.txt", "a") as archivo:
        archivo.write(nueva_asignatura + "\n")
    print("Asignatura añadida correctamente.")
    
        #mostrar la lista actualizada de asignaturas
    print("Lista actualizada de asignaturas:")
    for asignatura in asignaturas:
        print(asignatura)

