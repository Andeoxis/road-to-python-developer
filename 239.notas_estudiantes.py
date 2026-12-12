estudiantes = [
    {"nombre": "Ana", "notas": [90, 85, 95]},
    {"nombre": "Luis", "notas": [70, 80, 75]},
    {"nombre": "Maria", "notas": [100, 98, 99]},
]

for e in estudiantes:
    promedio = sum(e["notas"]) / len(e["notas"])
    e["promedio"] = round(promedio, 1)
    print(f"{e['nombre']} - Notas: {e['notas']} - Promedio: {e['promedio']}")

nombre = input("\nNuevo estudiante: ")
n1 = int(input("Nota 1: "))
n2 = int(input("Nota 2: "))
n3 = int(input("Nota 3: "))
estudiantes.append({"nombre": nombre, "notas": [n1, n2, n3]})

print("\nLista final:")
mejor = estudiantes[0]
for e in estudiantes:
    promedio = sum(e["notas"]) / len(e["notas"])
    print(f"{e['nombre']}: {promedio:.1f}")
    if promedio > sum(mejor["notas"]) / len(mejor["notas"]):
        mejor = e

print(f"\nMejor estudiante: {mejor['nombre']}")
print(f"Total estudiantes: {len(estudiantes)}")