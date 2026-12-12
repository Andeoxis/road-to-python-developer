lista = ['rojo', 'azul', 'rojo', 'verde', 'azul', 'rojo']
conteo = {}

for color in lista:
    if color not in conteo:
        conteo[color] = 1
    else:
        conteo[color] = conteo[color] + 1

for color in conteo:
    print(f'{color}: {conteo[color]}')