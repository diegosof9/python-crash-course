ciudades_favoritas = {
    'sofi': ['paris', 'tokyo'],
    'diego': ['roma', 'barcelona'],
    'armando': ['ciudad de méxico'],
    'mónica': ['montreal', 'san francisco']
}

# print(lugares_favoritos)

for nombre, ciudades in ciudades_favoritas.items():

    if len(ciudades) > 1:
        
        print(f"\nCiudades favoritas de {nombre.title()}:")
    
    else:

        print(f"\nCiudad favorita de {nombre.title()}:")

    for ciudad in ciudades:

        print(f"\t-{ciudad.title()}")

print()