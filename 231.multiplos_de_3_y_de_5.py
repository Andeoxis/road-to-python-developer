contador = {}
contador['ambos'] = 0
contador['solo_3'] = 0
contador['solo_5'] = 0
contador['ninguno'] = 0

for numero in range(1, 16):
    if numero % 3 == 0 and numero % 5 == 0:
        contador['ambos'] = contador['ambos'] + 1
    elif numero % 3 == 0:
        contador['solo_3'] = contador['solo_3'] + 1
    elif numero % 5 == 0:
        contador['solo_5'] = contador['solo_5'] + 1
    else:
        contador['ninguno'] = contador['ninguno'] + 1

print(contador)
        
