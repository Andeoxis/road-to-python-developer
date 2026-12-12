contactos = [
    {"nombre": "Ana", "telefono": "77712345", "ciudad": "Cochabamba"},
    {"nombre": "Luis", "telefono": "77767890", "ciudad": "La Paz"},
    {"nombre": "Pedro", "telefono": "77711122", "ciudad": "Santa Cruz"},
]

print("=== AGENDA ===")
for c in contactos:
    print(f"{c['nombre']} - {c['telefono']} - {c['ciudad']}")

nombre = input("\nNuevo contacto: ")
telefono = input("Teléfono: ")
ciudad = input("Ciudad: ")
contactos.append({"nombre": nombre, "telefono": telefono, "ciudad": ciudad})

buscar = input("\nBuscar por nombre: ")
encontrado = False
for c in contactos:
    if c["nombre"].lower() == buscar.lower():
        print(f"Encontrado: {c['telefono']} - {c['ciudad']}")
        encontrado = True
        break
if not encontrado:
    print("No está en la agenda")

print(f"\nTotal contactos: {len(contactos)}")
ciudades = [c["ciudad"] for c in contactos]
print(f"Ciudades: {ciudades}")