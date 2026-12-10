lista = ['ana', 'alberto', 'luis', 'laura', 'lucia', 'pedro', 'paula', 'ana']
contador = {}

for nombre in lista:
    inicial = nombre[0]
    if inicial not in contador:
        contador[inicial] = 1
    else:
        contador[inicial] = contador[inicial] + 1

print(contador)