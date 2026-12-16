numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 2, 4, 6]
numeros_sin_repetir = set(numeros)

pares = set()
impares = set()

for numero in numeros_sin_repetir:
    if numero % 2 == 0:
        pares.add(numero)
    else:
        impares.add(numero)

print(f"Sin repetidos: {numeros_sin_repetir}")
print(f"Pares: {pares}")
print(f"Impares: {impares}")