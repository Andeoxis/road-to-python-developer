lista = ['comida:15', 'transporte:5', 'comida:20', 'ocio:30', 'transporte:8', 'comida:10']
total_gastado = {}
cantidad_gastos = {}

for gasto in lista:
    categoria = gasto.split(':')[0]
    monto = int(gasto.split(':')[-1])

    if categoria not in total_gastado:
        total_gastado[categoria] = monto
    else:
        total_gastado[categoria] = total_gastado[categoria] + monto

    if categoria not in cantidad_gastos:          # <- ahora con sangría
        cantidad_gastos[categoria] = 1
    else:
        cantidad_gastos[categoria] = cantidad_gastos[categoria] + 1

for categoria in total_gastado:
    print(f'{categoria}: {cantidad_gastos[categoria]} gastos, total {total_gastado[categoria]}')