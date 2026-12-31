""" cantidad_bicicletas = int(input("¿Cuántas bicicletas deseas almacenar?: "))

bicicletas = []

print()

while cantidad_bicicletas > 0:

    bicicletas.append(input("Ingresa una marca de bicicleta: "))
    cantidad_bicicletas -= 1

print("\n" + "*"*30)

for bicicleta in bicicletas:

    print(f"Bicicleta: {bicicleta.title()}")

print("*"*30)

print(f"Stock de bicicletas en el almacén: {str(len(bicicletas))}\n")
 """
""" -------------------------------------------------------- """

bicicletas_dos = []

opcion = 'Y'
texto = "Ingresa (Y) si deseas continuar ingresando bicicletas y (N) si no lo deseas: "

while opcion == 'Y':

    bicicletas_dos.append(input("Ingresa la marca de la bicicleta: "))

    opcion = input(texto).upper()

print("\n"*2)

for bicicleta in bicicletas_dos:

    print(f"Bicicleta: {bicicleta.title()}")

print(bicicletas_dos)

print("Longitud lista bicicletas_dos: " + str(len(bicicletas_dos)))

print(bicicletas_dos[1])

print(bicicletas_dos[0].lower())

print(bicicletas_dos[-1])

message = f"My first bicycle was a {bicicletas_dos[0].title()}"

print(message)