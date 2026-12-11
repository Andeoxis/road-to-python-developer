lista = ['comida:15', 'transporte:5', 'comida:20', 'ocio:30', 'transporte:8', 'comida:10']
contador = {}

for gasto in lista:
    categoria = gasto.split(':')[0]
    monto = int(gasto.split(':')[-1])
    if categoria not in contador:
        contador[categoria] = monto
    else:
        contador[categoria] = contador[categoria] + monto
print(contador)
