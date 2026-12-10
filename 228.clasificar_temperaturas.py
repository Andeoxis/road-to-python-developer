lista_de_temperaturas_en_grados = [5, 12, 18, 25, 30, 8, 22, 35, 15, 28]
conteo = {}
conteo['frio'] = 0
conteo['templado'] = 0
conteo['calor'] = 0

for temperatura in lista_de_temperaturas_en_grados:
    if temperatura < 15:
        conteo['frio'] = conteo['frio'] + 1
    elif 15 <= temperatura <= 25:
        conteo['templado'] = conteo['templado'] + 1
    else:
        conteo['calor'] = conteo['calor'] + 1
print(f'calor: {conteo['calor']}')
print(f'frio: {conteo['frio']}')
print(f'templado: {conteo['templado']}')
