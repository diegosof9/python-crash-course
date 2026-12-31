""" Crear perfil de usuario """
def perfil_usuario(ciudad, campo_estudio, edad='Sin registro', **info_usuario):

    info_usuario['ciudad'] = ciudad
    info_usuario['campo_estudio'] = campo_estudio
    info_usuario['edad'] = edad

    return info_usuario

""" Mostrar perfil de usuario """
def muestra_datos_usuario(datos_usuario):

    print()

    """ Solución 1 """
    for clave, valor in datos_usuario.items():

        if type(valor) == int:
            
            valor = str(valor)

        print(f"{clave}: {valor.title()}")

    """ Solución 2 """
    # print(f"Nombre: {datos_usuario['nombre_usuario'].title()}\
        # \nApellido: {datos_usuario['apellido_usuario'].title()}\
        # \nEdad: {datos_usuario['edad']}\
        # \nCiudad: {datos_usuario['ciudad'].title()}\
        # \nCampo de Estudio: {datos_usuario['campo_estudio'].title()}")
       
# print(datos_usuario)

datos_usuario_1 = perfil_usuario('xalapa', 'astronauta', nombre_usuario='sofía', apellido_usuario='hernández')
datos_usuario_2 = perfil_usuario('xalapa', 'programador', edad=36, nombre_usuario='diego', apellido_usuario='hernández')

muestra_datos_usuario(datos_usuario_1)
# print(len(datos_usuario_1))
muestra_datos_usuario(datos_usuario_2)
# print(datos_usuario)

# print()