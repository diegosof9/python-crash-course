ruta_archivo = '/Users/diegosof/Dropbox/Python/Python Crash Course/aprendiendo_python/archivo_texto/conocimientos_python.txt'

""" with open(ruta_archivo) as objeto_archivo:

    contenido_archivo = objeto_archivo.read()

print(contenido_archivo)

print()

with open(ruta_archivo) as objeto_archivo:

    for linea in objeto_archivo:

        print(linea.rstrip())

print() """

with open(ruta_archivo) as objeto_archivo:

    lista_lineas = objeto_archivo.readlines()

print(lista_lineas)
print(f"Longitud lista: {len(lista_lineas)}")

print()

for linea in lista_lineas:

    print(linea.rstrip())

print()

for linea in lista_lineas:   

    print(linea.replace('Python', 'C').rstrip())

print()