lista_de_ventas = ['pan:3', 'leche:2', 'pan:1', 'huevos:12', 'leche:4', 'pan:2']
contador = {}

for venta in lista_de_ventas:
    producto = venta.split(':')[0]
    cantidad = int(venta.split(':')[-1])
    
    if producto not in contador:
        contador[producto] = cantidad
    else:
        contador[producto] = contador[producto] + cantidad
print(contador)