animales = ['perro', 'gato', 'perro', 'pez', 'gato', 'perro']
conteo = {}

for animal in animales:
    if animal in conteo:                          
        conteo[animal] = conteo[animal] + 1       
    else:
        conteo[animal] = 1         # hueco 3

print(conteo)