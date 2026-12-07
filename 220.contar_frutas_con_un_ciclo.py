frutas = ['manzana', 'pera', 'manzana', 'uva', 'pera', 'manzana']
conteo = {}

for fruta in frutas:
    print(fruta)
    if fruta in conteo:
        conteo[fruta] = conteo[fruta] + 1
    else:
        conteo[fruta] = 1
print(conteo)