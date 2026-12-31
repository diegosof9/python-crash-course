def enviando_mensajes(lista_mensajes, mensajes_enviados):

    enumera_mensajes = 1

    while lista_mensajes:

        mensaje_actual = lista_mensajes.pop(0)

        print(f"\n{enumera_mensajes}) {mensaje_actual.capitalize()}")                        
        
        mensajes_enviados.append(mensaje_actual)

        enumera_mensajes += 1
    
    print("\n" + 45 * "-")

    print(f"\ncopia_lista_mensajes: {lista_mensajes}")
    print(f"\nmensajes_enviados: {mensajes_enviados}")


lista_mensajes = ['hola Sofi', 'quiero programar', 'si no es ahora cuando, si no soy yo quien']
copia_lista_mensajes = lista_mensajes[:]
mensajes_enviados = []


enviando_mensajes(copia_lista_mensajes, mensajes_enviados)

print(f"\nlista_original: {lista_mensajes}")

print()