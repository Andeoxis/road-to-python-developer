libros = [
    {"titulo": "Python fácil", "autor": "Ana", "prestado": False},
    {"titulo": "Hacking ético", "autor": "Luis", "prestado": True},
    {"titulo": "Blender 3D", "autor": "Maria", "prestado": False},
]

print("=== BIBLIOTECA ===")
for libro in libros:
    estado = "Prestado" if libro["prestado"] else "Disponible"
    print(f"{libro['titulo']} - {libro['autor']} - {estado}")

titulo = input("\nNuevo libro: ")
autor = input("Autor: ")
libros.append({"titulo": titulo, "autor": autor, "prestado": False})

prestar = input("\n¿Qué libro quieres prestar? ")
for libro in libros:
    if libro["titulo"].lower() == prestar.lower():
        if not libro["prestado"]:
            libro["prestado"] = True
            print(f"Prestaste: {libro['titulo']}")
        else:
            print("Ya estaba prestado")
        break
else:
    print("Ese libro no existe")

disponibles = [l["titulo"] for l in libros if not l["prestado"]]
print(f"\nDisponibles: {disponibles}")
print(f"Total libros: {len(libros)}")