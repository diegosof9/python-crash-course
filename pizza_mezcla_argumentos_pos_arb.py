def hacer_pizza(tamaño, *ingredientes):#el asterisco(*) indica que se está creando una tupla

    print(f"\nHacer una pizza de {tamaño} pulgadas con los siguientes ingredientes: ")

    for ingrediente in ingredientes:

        print(f"\n\t- {ingrediente}")

hacer_pizza(24, 'pepperoni', 'chorizo')
hacer_pizza(12, 'jamón')
hacer_pizza(16, 'champiñón', 'piña', 'queso')

print()