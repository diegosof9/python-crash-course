import json

numeros = [2, 3, 5, 6, 12, 37, 83, "s", 3.4, 2012]

nombre_archivo = 'números.json'

with open(nombre_archivo, 'w') as f:

    json.dump(numeros, f)

    print(numeros)