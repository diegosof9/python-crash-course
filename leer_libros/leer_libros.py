def contar_palanbras(nombre_archivo):
    
    """ Contar el número aproximado de palabras en un archivo. """
    try:    
        
        with open(nombre_archivo, encoding = 'utf-8') as f:
            
            contenido = f.read()
    
    except FileNotFoundError:
        
        # print(f"Lo siento, el archivo {nombre_archivo} no existe.")
        pass
    
    else:
        
        # print(contenido)
        # print(type(contenido))
        palabras = contenido.split()#Almacenar cada palabra por separado dentro de una lista.
        # print(palabras)
        numero_palabras = len(palabras)#Almacenar la longitud de la lista "palabras", esto para conocer la cantidad de palabras de cada archivo.

        print(f"El libro {nombre_archivo} tiene alrededor de {numero_palabras} palabras.")

""" libro = "Alice in Wonderland"

print(libro.split()) """

nombres_archivos = ['alicia.txt', 'siddhartha.txt', 'wmoby_dick.txt', 'little_women.txt']

for nombre_archivo in nombres_archivos:

    contar_palanbras(nombre_archivo)