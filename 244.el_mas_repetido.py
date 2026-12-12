lista = ['pan', 'leche', 'pan', 'huevos', 'leche', 'pan', 'pan', 'huevos']
conteo = {}

for producto in lista:
    if producto not in lista:
        conteo[producto] = 1
    else:
        conteo[producto] = conteo[producto] + 1

for producot in conteo:
    if conteo[producto] > maximo:
        maximo = 