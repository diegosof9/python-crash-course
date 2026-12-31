def saludo_lista_usuarios(usuarios):
    
    """Imprimir un saludo sencillo para cada usuario de la lista."""
    for usuario in usuarios:

        print(f"\nHola {usuario.title()}, has ingresado al sistema.")

lista_usuarios = ['sofi', 'maricela', 'diego', 'alejandra', 'juan ramón']

saludo_lista_usuarios(lista_usuarios)

print()