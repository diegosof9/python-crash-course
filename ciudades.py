ciudades = {
    'xalapa': {
        'población': 443063,
        'país': 'méxico',
    },

    'tokyo': {
        'población': 13000000,
        'país': 'japón',        
    },

    'parís': {
        'población': 2000000,
        'país': 'francia',
    },

    'roma': {
        'población': 2800000,
        'país': 'italia',
    },
}

for ciudad, datos_ciudad in ciudades.items():

    print(f"\n{ciudad.title()}")

    print(f"\tPoblación: {datos_ciudad['población']}\
          \n\tPaís: {datos_ciudad['país'].title()}")

print()