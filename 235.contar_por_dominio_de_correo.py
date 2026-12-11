lista_de_correos = ['ana@gmail.com', 'luis@hotmail.com', 'maria@gmail.com', 'pedro@yahoo.com', 'rosa@gmail.com', 'juan@hotmail.com']
contador = {}

for correo in lista_de_correos:
    dominio = correo.split('@')[-1]
    if dominio not in contador:
        contador[dominio] = 1
    else:
        contador[dominio] = contador[dominio] + 1
print(contador)