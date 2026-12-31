numeros_favoritos = {
    'sofi': [9, 35],
    'diego armando': [3, 2, 52, 45],
    'gaby': [3],
}

for nombre, numeros in numeros_favoritos.items():

    if len(numeros) > 1:
        
        print(f"\nNúmeros favoritos de {nombre.title()}:")

    else:

        print(f"\nNúmero favorito de {nombre.title()}:")

    for numero in numeros:

        print(f"\t-{numero}")

print()