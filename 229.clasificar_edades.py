lista = [4, 15, 30, 70, 12, 17, 18, 64, 65, 8]
contador = {}
contador['ninos'] = 0
contador['adolecentes'] = 0
contador['adultos'] = 0
contador['mayores'] = 0

for edad in lista:
    if edad < 12:
        contador['ninos'] = contador['ninos'] + 1
    elif 12 <= edad <= 17:
        contador['adolecentes'] = contador['adolecentes'] + 1
    elif 18 <= edad <= 64:
        contador['adultos'] = contador['adultos'] + 1
    else:
        contador['mayores'] = contador['mayores'] + 1

print(contador)