def leer_archivo(nombre_archivo):

    try:

        with open(nombre_archivo, encoding = 'utf-8') as f:

            contenido_libro = f.read()

            return contenido_libro
    
    except FileNotFoundError:

        print(f"Lo sentimos, el archivo {nombre_archivo} no existe en nuestra base de datos.")
    

def contar_palabras():

    for nombre_archivo in nombres_archivos:
        
        print(f"\n**********ANALICEMOS EL LIBRO {nombre_archivo}.**********")

        contenido_libro = leer_archivo(nombre_archivo)

        # print(contenido_libro)

        if contenido_libro != None:

            palabra_a_contar = input("Ingresa la palabra que deseas contar: ").lower()

            cantidad_palabra = contenido_libro.lower().count(palabra_a_contar)

            print(f"La palabra '{palabra_a_contar}' aparece {cantidad_palabra} veces dentro del libro {nombre_archivo}.")
    
    print()


nombres_archivos = ['siddhartha.txt', 'moby_dick.txt']

contar_palabras()