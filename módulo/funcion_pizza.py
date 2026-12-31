def hacer_pizza(tamaño,*ingredientes):

    print(f"\nHaciendo una pizza de {tamaño} centimetros con los siguientes ingredientes: ")

    for no, ingrediente in enumerate(ingredientes, start=1):

        print(f"\n\t{no}.- {ingrediente.title()}")
    
    print()