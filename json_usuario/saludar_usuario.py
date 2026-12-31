import json

nombre_archivo = 'nombre_usuario.json'

with open(nombre_archivo) as f:

    nombre_usuario = json.load(f)
    print(f"Bienvenido(a) de nuevo, {nombre_usuario}")