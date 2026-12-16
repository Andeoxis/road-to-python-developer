numeros = [12, 45, 3, 67, 23, 89, 5]
mayor = numeros[0]
menor = numeros[0]

for numero in numeros:
    if numero > mayor:
        mayor = numero
    if numero < menor:
        menor = numero

print(f"Lista: {numeros}")
print(f"Mayor: {mayor}")
print(f"Menor: {menor}")