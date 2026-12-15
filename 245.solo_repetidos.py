numeros = [1, 2, 3, 2, 4, 1, 5, 3, 3]
vistos = []
repetidos = []

for numero in numeros:
    if numero not in vistos:
        vistos.append(numero)
    else:
        # Ya lo vimos antes, entonces es repetido
        if numero not in repetidos:
            repetidos.append(numero)

print(f"Lista original: {numeros}")
print(f"Solo los repetidos: {repetidos}")