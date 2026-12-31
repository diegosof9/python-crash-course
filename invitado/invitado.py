ruta_archivo_invitado = '/Users/diegosof/Dropbox/Python/Python Crash Course/invitado/invitado.txt'

with open(ruta_archivo_invitado, 'a') as objeto_archivo:
    
    bandera = True
    opcion = ''
    marco = ('\n' + ("*" * 83))
    
    while bandera:
        
        opcion = input("\n¿Deseas ingresar un invitado a la lista?: ").lower()

        while opcion != 'si' and opcion != 'no':

                print("\nError, la opción ingresada no existe, inténtalo de nuevo.")
                opcion = input("\n¿Deseas ingresar un invitado a la lista?: ").lower()
                
        if opcion == 'si':
            
            nombre_invitado = input(f"{marco}\nHola, Bienvenido(a). Agregarémos el nombre del invitado(a) a la lista de invitados.{marco}\
                \n¿Cuál es el nombre completo del invitado?: ")
            
            objeto_archivo.write(nombre_invitado.title() + '\n')
        
            """ elif opcion == 'no':

            bandera = False """
        else:
            
            bandera = False


for linea in open(ruta_archivo_invitado):

    print(linea, end = "")


with open(ruta_archivo_invitado) as f:

    for linea in f:

        print(linea, end = "")