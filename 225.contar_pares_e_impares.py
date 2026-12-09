numeros = [1,2,3,4,5,6,7,8,9]
conteo = {}
conteo['pares'] = 0
conteo['impares'] = 0

for numero in numeros:
    if numero % 2 == 0:
        conteo['pares'] = conteo['pares'] + 1
    else:
        conteo['impares'] = conteo['impares'] + 1


print(f"pares: {conteo['pares']}")
print(f"impares: {conteo['impares']}")
print(type(conteo))