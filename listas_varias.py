ingredientes_disponibles = ['champiñones', 'pepperoni', 'piña', 
                            'pimientos verdes', 'extra queso']

ingredientes_solicitados = ['extra queso', 'papas fritas', 'champiñones', 'carnes frías']


for ingrediente_cliente in ingredientes_solicitados:

    if ingrediente_cliente in ingredientes_disponibles:

        print(f'Agregando {ingrediente_cliente}')
    
    else:
        print(f'Lo sentimos, NO tenemos {ingrediente_cliente}')

print("\nTerminaste de hacer tu pizza!!!")