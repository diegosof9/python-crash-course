'''Versión 1'''
indicaciones = "\nIngresa un ingrediente que llevará tu pizza: "

contador_ingredientes = 0

while contador_ingredientes < 3:

    ingrediente_cliente = input(indicaciones)

    contador_ingredientes += 1

print()

"""Versión 2"""
bandera = True

while bandera:

    ingrediente_cliente = input(indicaciones)

    if ingrediente_cliente == '':

        bandera = False

print()

#Versión 3
while True:

    ingrediente_cliente = input(indicaciones)

    if ingrediente_cliente == 'salir':

        break

print()