import json

nombre_archivo = 'números.json'

with open(nombre_archivo) as f:

    numeros = json.load(f)

print(numeros)