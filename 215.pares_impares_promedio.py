lista_de_numeros_al_azar = []
lista_de_numeros_pares = []
lista_de_numeros_impares = []
for numeros in range(1,11):
    numeros_pedidos = int(input(f'Ingrese algun numero ({numeros}): \n'))
    lista_de_numeros_al_azar.append(numeros_pedidos)
    if numeros_pedidos % 2 == 0:
        lista_de_numeros_pares.append(numeros_pedidos)
    else:
        lista_de_numeros_impares.append(numeros_pedidos)
    

print(f'lista de numeros al azar: {lista_de_numeros_al_azar}\n')
print(f'lista de numeros pares: {lista_de_numeros_pares}\n')
print(f'lista de numeros impares: {lista_de_numeros_impares}\n')