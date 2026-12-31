from random import randint


lista = []
total_numeros = 0
bandera = True
total_iteraciones = 1

# for x in range(11):

while bandera:

    while len(lista) < 11:

        numero_aleatorio = randint(-5, 5)
        print(numero_aleatorio)
        total_numeros += 1
    
        if numero_aleatorio not in lista:
        
            lista.append(numero_aleatorio)
    
    
    lista.sort()
    print(lista)
    print(len(lista))
    print(f"Números ingresados: {total_numeros}")
    print(f"Total iteraciones: {total_iteraciones}\n\n")


    if total_numeros == 11:

        bandera = False

    else:

        lista = []
        total_numeros = 0
        total_iteraciones += 1
       

# print("----------------------------------------------------")

""" for num in range(-5,6):

    print(num) """