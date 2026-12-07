animales = ['perro', 'gato', 'perro', 'pez', 'gato', 'perro']
conteo = {}

for animal in animales:
    if animal in conteo:                          # hueco 1
        conteo[animal] = conteo[animal] + 1        # hueco 2
    else:
        conteo[animal] = 1         # hueco 3

print(conteo)