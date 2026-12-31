gente = [
    {
        'nombre': 'carolina irene', 
        'apellido': 'arrache', 
        'edad': 30, 
        'ciudad': 'xalapa'
    },

    {
        'nombre': 'sofía',
        'apellido': 'hernández',
        'edad': 9,
        'ciudad': 'xalapa',
    },

    {
        'nombre': 'diego',
        'apellido': 'hernández',
        'edad': 35,
        'ciudad': 'xalapa',
    },

    {
        'nombre': 'juan ramón',
        'apellido': 'hernández',
        'edad': 37,
        'ciudad': 'xalapa',
    },
]

""" for persona in gente:

    print(persona) """

cuenta_personas = 0

for lista_personas in gente:

    """ print(lista_personas)

    continue """

    cuenta_personas += 1

    print(f"\n<<<<<<<<Datos Persona {cuenta_personas}>>>>>>>>")

    print(f"\n\tNombre: {lista_personas['nombre'].title()}\
            \n\tApellido: {lista_personas['apellido'].title()}\
            \n\tEdad: {lista_personas['edad']} años\
            \n\tCiudad: {lista_personas['ciudad'].title()}")
    
print(f"\nTotal de personas almacenadas: {len(gente)}\n")