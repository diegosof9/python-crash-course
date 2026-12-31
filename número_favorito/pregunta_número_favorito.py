import json

número_favorito = input("¿Cuál es tu número favorito?: ")

nombre_archivo = 'número_favorito.json'

with open(nombre_archivo, 'w') as f:

    json.dump(número_favorito, f)