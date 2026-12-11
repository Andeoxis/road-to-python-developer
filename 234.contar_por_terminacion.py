lista = ['foto.jpg', 'notas.txt', 'cv.pdf', 'playa.jpg', 'tarea.txt', 'libro.pdf', 'luna.jpg', 'datos.csv']
contador = {}

for archivo in lista:
    extension = archivo.split('.')
    extension = extension[-1]
    if extension not in contador:
        contador[extension] = 1
    else:
        contador[extension] = contador[extension] + 1
print(contador)