lista = ['sol', 'casa', 'elefante', 'pan', 'computadora', 'luz', 'perro', 'mar', 'ventana']
contador = {}
contador['cortas'] = 0
contador['medianas'] = 0
contador['largas'] = 0

for palabra in lista:
    if len(palabra) <= 3:
        contador['cortas'] = contador['cortas'] + 1
    elif 4 <= len(palabra) <= 6:
        contador['medianas'] = contador['medianas'] + 1
    else:
        contador['largas'] = contador['largas'] + 1
print(contador)