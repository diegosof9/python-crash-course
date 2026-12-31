import json

nombre_archivo = 'nombre_usuario.json'

try:

    with open(nombre_archivo) as f:

        nombre_usuario = json.load(f)

except FileNotFoundError:

    nombre_usuario = input('¿Cuál es tu nombre?: ')

    with open(nombre_archivo, 'w') as f:

        json.dump(nombre_usuario, f)

else:

    print(f"Bienevenido(a) de nuevo, {nombre_usuario}")