""" #Ejemplo 1

edad_persona = int(input("¿Cuál es tu edad?: "))

if edad_persona < 4:

    print("El costo de tu entrada es de $0.00")

elif edad_persona < 18:

    print("El costo de tu entrada es de $25.00")

else:

    print("El costo de tu entrada es de $40.00")    

#/////////////////////////////////////////////////////////////////

#Ejemplo 2

print()

costo = 0

edad_persona = int(input("¿Cuál es tu edad?: "))

if edad_persona < 4:

    costo = 0.00

elif edad_persona < 18:

    costo = 25.00

else:

    costo = 40.00

print(f"El costo de tu entrada es de ${costo}") """


#/////////////////////////////////////////////////////////////////

#Ejemplo 3

edad_persona = int(input("¿Cuál es tu edad?: "))

if edad_persona < 4:

    costo_entrada = 0

elif edad_persona < 18:

    costo_entrada = 25

elif edad_persona < 65:

    costo_entrada = 40

else: 

    costo_entrada = 20

print(f"\nEl costo de tu entrada al parque de diversiones es: ${float(costo_entrada)}\n")

#/////////////////////////////////////////////////////////////////

#Ejemplo 4

edad_persona = int(input("¿Cuál es tu edad?: "))

if edad_persona < 4:

    costo_entrada = 0.00

elif edad_persona < 18:

    costo_entrada = 25.00

elif edad_persona < 65:

    costo_entrada = 40.00

elif edad_persona >= 65:

    costo_entrada = 20.00

print(f"\nEl costo de tu entrada es de: ${costo_entrada}\n")