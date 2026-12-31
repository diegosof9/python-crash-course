usuarios = {
    'aeinstein': {
        'nombre': 'albert',
        'apellido': 'einstein',
        'ubicacion': 'princeton',
    },

    'mcurie':{
        'nombre': 'marie',
        'apellido': 'curie',
        'ubicacion': 'paris',
    },

    'shernandez':{
        'nombre': 'sofía',
        'apellido': 'hernández',
        'ubicacion': 'xalapa',
    },

    'dhernandez': {
        'nombre': 'diego',
        'apellido': 'hernández',
        'ubicacion': 'xalapa',
    },
}

for username, info_usario in usuarios.items():

    print(f"\n-->Nombre de usuario: {username}")

    nombre_completo = f"{info_usario['nombre']} {info_usario['apellido']}"
    ubicacion = info_usario['ubicacion']

    print(f"\tNombre completo: {nombre_completo.title()}")
    print(f"\tUbicación: {ubicacion.title()}")