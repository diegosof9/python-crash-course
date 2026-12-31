datos_muñeca = {
    'nombre': 'carolina irene', 
    'apellido': 'arrache', 
    'edad': 30, 
    'ciudad': 'xalapa'
    }

print(f"Nombre: {datos_muñeca['nombre'].title()}\
    \nApellido: {datos_muñeca['apellido'].title()}\
    \nEdad: {datos_muñeca['edad']}\
    \nCiudad: {datos_muñeca['ciudad'].title()}")

print()

for c, v in datos_muñeca.items():
    
    v = str(v) 

    print(f"{c.title()}: {v.title()}")

    # print(type(v))