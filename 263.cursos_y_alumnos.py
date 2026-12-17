cursos = [
    {"nombre": "python", "alumnos": 20},
    {"nombre": "html", "alumnos": 15},
    {"nombre": "java", "alumnos": 10},
]
for curso in cursos:
    print(curso["nombre"], curso["alumnos"])
nombre = input("Curso nuevo: ").lower()
alumnos = int(input("Alumnos: "))
cursos.append({"nombre": nombre, "alumnos": alumnos})
total = 0
for curso in cursos:
    print(curso["nombre"], curso["alumnos"])
    total = total + curso["alumnos"]
print("Total de alumnos:", total)