lista = ["ana", "luis", "maria", "luis", "pedro", "luis"]
print(f"Lista original: {lista}")

borrar = input("¿Qué nombre quieres borrar? ").lower()

nueva = []
for nombre in lista:
    if nombre != borrar:
        nueva.append(nombre)

print(f"Lista sin {borrar}: {nueva}")