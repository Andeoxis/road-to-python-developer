lista = [5, 10, 50, 51, 99, 3, 25, 100]
contador = {}
contador['barato'] = 0
contador['normales'] = 0
contador['caros'] = 0

for precio in lista:
    if precio < 10:
        contador['barato'] = contador['barato'] + 1
    elif 10 <= precio <= 50:
        contador['normales'] = contador['normales'] + 1
    else:
        contador['caros'] = contador['caros'] + 1
print(contador)

