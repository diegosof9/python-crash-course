import json

nombre_archivo = 'número_favorito.json'

with open(nombre_archivo) as f:

    número_favorito = json.load(f)

print(f"Tu número favorito es: {número_favorito}")