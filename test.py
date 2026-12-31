bandera = True
cantidad_iteraciones = 0

while bandera:

    cantidad_iteraciones += 1

    print(cantidad_iteraciones)
    
    print("Soy verdadero")

    respuesta = input("¿Sigues siendo \"verdadero\"?: ").upper()

    if respuesta == "NO":

        bandera = False

    print(bandera)

print("\nSaliste de la aplicación..." + 
      "\n" + "Cantidad de iteraciones: " + str(cantidad_iteraciones) + "\n")