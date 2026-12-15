palabras = []

for i in range(5):
    palabra = input(f"Escribe la palabra {i + 1}: ")
    palabras.append(palabra)

al_reves = []
for palabra in palabras:
    # Insertar al inicio hace que quede al revés
    al_reves.insert(0, palabra)

print(f"Lista normal: {palabras}")
print(f"Lista al revés: {al_reves}")