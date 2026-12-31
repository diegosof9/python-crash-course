import json


nombre_archivo = 'número_favorito.json'

try:

    with open(nombre_archivo) as f:

        número_favorito = json.load(f)
    
except FileNotFoundError:

    número_favortio = int(input("¿Cuál es tu número favorito?: "))

    with open(nombre_archivo, 'w') as f:

        json.dump(número_favortio, f)

else:

    print(f"Tu número favorito es: {número_favorito}")