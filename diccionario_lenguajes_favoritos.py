lenguajes_favoritos = {
    'sofi': ['python', 'java'],
    'diego armando': ['python'],
    'daniela': ['c', 'java script'],
    }

#print(lenguajes_favoritos)

lenguajes_favoritos['paula'] = ['c++', 'c#', 'Php']

for nombre, lenguajes in lenguajes_favoritos.items():

    if len(lenguajes) == 1:

        print(f"\nEl lenguaje favorito de {nombre.title()} es:")

    else:

        print(f"\nLos lenguajes favoritos de {nombre.title()} son:")

    for lenguaje in lenguajes:

        if lenguaje.lower() == 'php':

            print(f"\t-{lenguaje.upper()}")

        else: 

            print(f"\t-{lenguaje.title()}")

print()