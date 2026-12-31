print("\n<<<<<Prueba uno>>>>>\n")

ingredientes_pizza = ['champiñones', 'pepperoni', 'pimientos verdes', 'piña', 'queso']

for ingrediente in ingredientes_pizza:

    print(f"Agregando {ingrediente}")

print("Terminaste de hacer tu pizza!!!")

print('\n=====================================================================')

print("\n<<<<<Prueba dos>>>>>\n")

for ingrediente in ingredientes_pizza:

    if ingrediente == 'pimientos verdes':

        print("Lo siento, ya no tenemos pimientos verdes")
    
    else:

        print(f"Agregando {ingrediente}")

print("Terminaste de hacer tu pizza!!!")     

print('\n=====================================================================')

print("\n<<<<<Prueba tres>>>>>\n")

ingredientes_pizza = []

if ingredientes_pizza:

    print("\nContiene ingredientes:\n")

    for ingredientes in ingredientes_pizza:

        print("-" + ingredientes)

    print("\nTerminaste de hacer tu pizza!!!")

else:

    print("¿Estás seguro de que quieres una pizza sencilla?")

print('\n=====================================================================')

print("\n<<<<<Little Test>>>>>\n")

test_adivina = False
contador_intentos = 0

print(not(test_adivina))

while not(test_adivina):

    contador_intentos += 1

    pregunta_usuario = input("¿Quieres seguir dentro del ciclo?: ").upper()

    if pregunta_usuario == 'NO':

        test_adivina = True

print(f'No. de intentos: {contador_intentos}')