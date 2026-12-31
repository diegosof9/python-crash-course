indicaciones = "\nPor favor ingresa el nombre de una ciudad que hayas visitado."
indicaciones += "\nIngresa 'salir' cuando hayas finalizado: "

ciudades = []

while True:

    ciudad = input(indicaciones)

    if ciudad.lower() == 'salir':

        break
    
    elif (len(ciudad) > 0 and ciudad != 'salir'):
        
        ciudades.append(ciudad)
        
        #print(ciudades)

        print(f"Me encantaría ir a {ciudad.upper()}")

print(ciudades)

print()