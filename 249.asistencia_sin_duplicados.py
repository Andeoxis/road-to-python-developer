asistencia = []
ya_marcaron = set()

print("Escribe 'salir' para terminar")

while True:
    nombre = input("Nombre: ").lower()

    if nombre == "salir":
        break

    if nombre in ya_marcaron:
        print("Ya marcaste asistencia")
        continue

    hora = input("Hora de llegada: ")

    asistencia.append({"nombre": nombre, "hora": hora})
    ya_marcaron.add(nombre)

print("\nLista de asistencia:")
for persona in asistencia:
    print(f"{persona['nombre']} - {persona['hora']}")