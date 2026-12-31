import json

""" def saludar_usuario():

    nombre_archivo = 'nombre_usuario.json'

    try:

        with open(nombre_archivo) as f:

            nombre_usuario = json.load(f)
    
    except FileNotFoundError:

        nombre_usuario = input("¿Cuál es tu nombre?: ")

        with open(nombre_archivo, 'w') as f:

            json.dump(nombre_usuario, f)
        
            print(f"{nombre_usuario}, te recordaremos cuando regreses!")
    
    else:

        print(f"Bienvenido(a) de nuevo {nombre_usuario.title()}!")

saludar_usuario() """

def obtener_usuario_almacenado():

    nombre_archivo = 'nombre_usuario.json'

    try:

        with open(nombre_archivo) as f:

            nombre_usuario = json.load(f)
    
    except FileNotFoundError:

        return None

    else:

        return nombre_usuario


def obtener_usuario_nuevo():

    nombre_usuario = input("¿Cuál es tu nombre?: ")

    nombre_archivo = 'nombre_usuario.json'

    with open(nombre_archivo, 'w') as f:

        json.dump(nombre_usuario, f)

    return nombre_usuario


def saludar_usuario():

    bandera = True

    nombre_usuario = obtener_usuario_almacenado()

    if nombre_usuario:

        verifica_usuario = input(f"¿Eres el usuario {nombre_usuario}?: ").lower()

        if verifica_usuario == 'no':

            bandera = False

    if nombre_usuario and bandera:

        print(f"¡Bienvenido(a) de nuevo {nombre_usuario.title()}!")
    
    else:
        
        nombre_usuario = obtener_usuario_nuevo()

        print(f"{nombre_usuario}, te recordaremos cuando regreses!")


saludar_usuario()