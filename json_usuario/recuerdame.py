import json

nombre_usuario = input('¿Cuál es tu nombre?: ')

nombre_archivo = 'nombre_usuario.json'

with open(nombre_archivo, 'w') as f:

    json.dump(nombre_usuario.title(), f)

    print(f"{nombre_usuario.title()}, te recordaremos cuando regreses.")