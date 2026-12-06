nombres = ['ana', 'luis', 'ana', 'maria', 'luis', 'pedro']
nombres_sin_duplicados = []
conteo = {}

for nombre in nombres:
    if nombre not in nombres_sin_duplicados:
        nombres_sin_duplicados.append(nombre)
        
print(f'Esta es la lista limpia: {nombres_sin_duplicados}')
nombres_eliminados_cantidad = len(nombres) - len(nombres_sin_duplicados)
print(f'Esta es la cantidad de nobres repetidos eliminados: {nombres_eliminados_cantidad}')

for acumulador_de_dicc in nombres:
    if acumulador_de_dicc in conteo:
        conteo[acumulador_de_dicc] += 1
    else:
        conteo[acumulador_de_dicc] = 1

for acumulador_de_dicc in conteo:
    print(f'{acumulador_de_dicc}: {conteo[acumulador_de_dicc]}')