def muestra_mensajes(lista_mensajes):

    for indice, mensaje in enumerate(lista_mensajes, start=1):

        print(f"\n{indice}) {mensaje.capitalize()}")

lista_mensajes = ['hola Sofi', 'quiero programar', 'si no es ahora cuando, si no soy yo quien']

muestra_mensajes(lista_mensajes)

print()