lista = [3, -1, 0, 7, -5, 0, 2, -8, 4]
conteo = {}
conteo['positivos'] = 0
conteo['negativos'] = 0
conteo['ceros'] = 0

for numero in lista:
    if numero > 0:
        conteo['positivos'] = conteo['positivos'] + 1
    elif numero == 0:
        conteo['ceros'] = conteo['ceros'] + 1
    else:
        conteo['negativos'] = conteo['negativos'] + 1

print(f'aprobados: {conteo['positivos']}')
print(f'negativos: {conteo['negativos']}')
print(f'ceros: {conteo['ceros']}')