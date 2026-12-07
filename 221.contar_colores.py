colores = ['rojo', 'azul', 'rojo', 'verde', 'azul', 'rojo', 'rojo']
conteo = {}

for color in colores:
    if color in conteo:
        conteo[color] = conteo[color] + 1
    else:
        conteo[color] = 1
print(conteo)