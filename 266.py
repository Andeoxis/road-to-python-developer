usuarios = {
    'anthony': '1234',
    'leandro': '4321',
    'sebastian': '7834',
    'baily': '6969'
}

while True:
    print('\n---- SISTEMA DE PRACTICA ----')
    print('Seleccione que es lo que desea hacer a continuacion:')
    print('1. Iniciar sesion')
    print('2. Crear nueva cuenta')
    print('3. Salir')

    # Aplicamos .strip().lower() para que acepte mayúsculas o espacios accidentales
    opcion = input('-> ').strip().lower()
    print('')

    match opcion:
        case '1' | 'iniciar sesion':
            while True:
                nombre = input('Ingrese su nombre de usuario: ').strip().lower()
                if nombre not in usuarios:
                    print('Nombre de usuario incorrecto. Intenta nuevamente.\n')
                    continue  # Vuelve al inicio del bucle sin pedir contraseña

                contrasena = input('Ingrese su contrasena: ')
                if contrasena != usuarios[nombre]:
                    print('Contrasena incorrecta. Intenta nuevamente.\n')
                    continue

                print(f'Bienvenido {nombre}.\n')
                break

        case '2' | 'crear nueva cuenta':
            nombre = input('Crea tu nombre de usuario: ').strip().lower()
            
            # Validamos que no esté vacío y que no exista ya
            if not nombre:
                print('Error: El nombre de usuario no puede estar vacio.')
                continue
            if nombre in usuarios:
                print('Error: Ese usuario ya existe.')
                continue  # Regresa al menú principal para evitar sobrescribir

            contrasena = input('Ingresa una contrasena (minimo 4 caracteres): ')
            if len(contrasena) <= 3:
                print('Error: La contrasena es muy corta.')
                continue  # Regresa al menú principal sin guardar

            # Forma correcta de agregar clave y valor al diccionario
            usuarios[nombre] = contrasena
            print(f'¡Cuenta creada con exito para {nombre}!')

        case '3' | 'salir':
            print('Saliendo del sistema...')
            break  # Más limpio que exit()

        case _:
            print('Opcion no valida. Intente nuevamente.')
