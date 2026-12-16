agenda = {}

while True:
    print("\n1. Agregar  2. Buscar  3. Ver todos  4. Salir")
    opcion = input("Elige: ")

    if opcion == "1":
        nombre = input("Nombre: ").lower()
        telefono = input("Teléfono: ")
        agenda[nombre] = telefono
        print("Guardado")

    elif opcion == "2":
        nombre = input("¿A quién buscas? ").lower()
        if nombre in agenda:
            print(f"{nombre}: {agenda[nombre]}")
        else:
            print("No existe")

    elif opcion == "3":
        for nombre, telefono in agenda.items():
            print(f"{nombre}: {telefono}")

    elif opcion == "4":
        break

    else:
        print("Opción no válida")