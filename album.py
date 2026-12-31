def crear_album(artista_grupo, nombre_album, no_canciones_album = None):

    info_album = {'artista/grupo': artista_grupo, 'nombre album': nombre_album}

    if no_canciones_album:

        info_album['no.canciones album'] = no_canciones_album
    
    else:
        
        info_album['no.canciones album'] = 'Sin dato'

    return info_album #Devuelve un diccionario


def ingresa_artistas():

	bandera = True

	while bandera:
		
		artista_grupo = input("\nIngresa tu artista o grupo favorito: ")
		nombre_album = input((f"De {artista_grupo} ingresa un álbum: "))
		
		album = crear_album(artista_grupo, nombre_album)
		
		print(album)

		consulta_usuario = input("\nDeseas seguir ingresando información...(si/no): ")
		
		while consulta_usuario.lower() != 'si' and consulta_usuario.lower() != 'no':
			
			print("\nError, ingresaste una opción no valida, por favor vuelve a intentarlo.")
			
			consulta_usuario = input("\nDeseas seguir ingresando información...(si/no): ")
			
		if consulta_usuario.lower() == 'no':
			
			bandera = False


def imprime_artistas(datos_artista):

	print()

	for info_artista, dato in datos_artista.items():#Recorre un Diccionario(clave,valor)

		# print(type(dato))

		""" Solución 1: convertir el tipo de dato a str(cadena de caractéres), solo para mostrar la información. """
		dato = str(dato)

		print(f"{info_artista.title()}: {dato.title()}")

		""" Solución 2: mostrar los datos de valor int(número entero) como string(str, cadena de caractéres)
		utilizando una condición, donde si el tipo de dato es un int imprimirá el dato sin formato. """
		
		""" if type(dato) == int:

			print(f"{info_artista}: {dato}")
		
		else:
			
			print(f"{info_artista}: {dato.title()}") """


album_1 = crear_album('coldplay', 'music of the spheres')

imprime_artistas(album_1)


album_2 = crear_album('oasis', 'definitely maybe', 12)

imprime_artistas(album_2)


album_3 = crear_album('michael jackson', 'thriller')

imprime_artistas(album_3)

""" print(album_1)
print(album_2)
print(album_3) """

# ingresa_artistas()