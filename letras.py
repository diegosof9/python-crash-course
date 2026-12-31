palabras = ['Python Crash Course', 'piense y hágase rico']

#print(len(palabra))

""" for letra in range(len(palabra)):
    
    if letra == 0:

        print("\nLibro:" + palabra[letra], end = '')

    else:

        print(palabra[letra], end = '')

print() """

libros = palabras[:]

cantidad_libros_favoritos = int(input("¿Ingresa la cantidad de libros favoritos?: "))

controlador = 1

while controlador <= cantidad_libros_favoritos:
    
    libros_usuario = libros.append(input(f"Libro favorito {controlador}: ")) 
    controlador += 1

for palabra_title in range(len(libros)):

    #print(palabras[palabra_title])
    libros[palabra_title] = libros[palabra_title].upper()

print(libros)

cantidad_libro = 1

for palabra in libros:

    print()
    
    for letra in range(len(palabra)):

        if letra == 0:
            
            print(f"Libro {cantidad_libro}: " + palabra[letra], end = '')
            cantidad_libro += 1

        else: 

            #if palabra[letra] != ' ':
                
            print(palabra[letra], end = '')

print()