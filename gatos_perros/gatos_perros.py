def leer_archivos(nombre_archivo):

    try:

        with open(nombre_archivo, encoding = 'utf-8') as f:

            contenido = f.read()
    
    except FileNotFoundError:

        # print(f"El archivo {nombre_archivo} no existe.")
        pass
    
    else:

        print(contenido + '\n')

archivos = ['gatos.txdt', 'perros.txt']

print()

for nombre_archivo in archivos:
    
    leer_archivos(nombre_archivo)