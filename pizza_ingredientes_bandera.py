indicaciones = '\nIngresa un ingrediente para elaborar tu pizza.'
indicaciones += '\nIngresa "salir" para cerrar la aplicación: '

bandera = True
ingredientes_pizza = []

while bandera:

    ingrediente_cliente = input(indicaciones)

    if ingrediente_cliente == 'salir':
        
        bandera = False
        
    else:

        print(f"\nVas a agregar el ingrediente {ingrediente_cliente}.")
        
        ingredientes_pizza.append(ingrediente_cliente)

print(f"\nIngredientes agregados: {str(ingredientes_pizza)}")