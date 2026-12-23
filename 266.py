diccionario = {'usuario':'anthony', 'contrasena':'1234'}

while True:
    try:
        nombre = input('Ingresa tu nombre de usuario: ').lower()
        if nombre != diccionario['usuario']:
            print('Error de usuario')
            raise ValueError
        contrasena = input('Ingresa tu contrasena: ')
        if contrasena != diccionario['contrasena']:
            print('Error de contrasena')
            raise ValueError
        print(f'Bievenido usuario {nombre}')
        break
    except ValueError:
        print('Intenta nuevamente.')
    
