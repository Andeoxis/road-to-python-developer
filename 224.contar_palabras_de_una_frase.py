palabrita = 'el gato y el perro y el pez'.split()
conteo = {}
print(type(palabrita))

for palabra in palabrita:
    if palabra in conteo:
        conteo[palabra] = conteo[palabra] + 1
    else:
        conteo[palabra] = 1
print(conteo)

for palabra in conteo:
    print(f'{palabra}: {conteo[palabra]}')