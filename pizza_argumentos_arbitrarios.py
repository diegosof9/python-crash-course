""" def hacer_pizza(*ingredientes):

    print(ingredientes)

hacer_pizza('pepperoni')
hacer_pizza('champiñones', 'pimientos verdes', 'extra queso')
 """
 
def hacer_pizza(*ingredientes):

    print("\nHacer una lista con los siguientes ingredientes: ")

    for ingrediente in ingredientes:

        print(f"\n\t- {ingrediente.title()}")

hacer_pizza('pepperoni')
hacer_pizza('champiñones', 'pimientos verdes', 'extra queso')

print()