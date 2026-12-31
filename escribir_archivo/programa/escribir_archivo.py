""" ruta_archivo = '/Users/diegosof/Dropbox/Python/Python Crash Course/escribir_archivo/archivo/test_escritura.txt'

with open(ruta_archivo, 'w') as objeto_archivo:

    objeto_archivo.write("Amo la programación en Python.\n")
    objeto_archivo.write("Amo mucho a mi hija\n")
    objeto_archivo.write("Me encanta estar con mi hija.") """

ruta_escritorio = '/Users/diegosof/Desktop/test_escritorio.txt'

with open(ruta_escritorio, 'a') as objeto_archivo:

    # objeto_archivo.write("Esta es una prueba.")
    objeto_archivo.write("\nDe nuevo estoy manipulando el archivo.")