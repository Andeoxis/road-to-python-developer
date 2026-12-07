conteo = {}

for letra in 'murcielago':
    if letra in conteo:
        conteo[letra] = conteo[letra] + 1
    else:
        conteo[letra] = 1
print(conteo)