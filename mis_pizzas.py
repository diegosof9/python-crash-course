mis_pizzas = ['pepperoni','hawaiana','champiñones']

amigo_pizzas = mis_pizzas[:]

print(mis_pizzas)

print(amigo_pizzas)

mis_pizzas.append('carnes frías')

print(mis_pizzas)

amigo_pizzas.append('cuatro quesos')

print(amigo_pizzas)

print("Mis pizzas favoritas son:")

contador_indices = 0

for pizza in mis_pizzas:

    if contador_indices != len(mis_pizzas)-1:

        print(pizza,end=",")

    else:

        print(pizza)
    
    contador_indices += 1

contador_indices = 0

print("Las pizzas favoritas de mi amigo son:")

for pizza in amigo_pizzas:

    if contador_indices != len(amigo_pizzas)-1:

        print(pizza,end=",")
    
    else:

        print(pizza)
    
    contador_indices += 1