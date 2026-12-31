# numeros_cubo = [7,5,6,8,9,7,2,35,7,1,7,7,9,5,646,7,7,65165165,1,7]

numeros_cubo = [numero**2 for numero in range(1,6)]

indice_lista = 0

for numero in numeros_cubo:

    if indice_lista != len(numeros_cubo)-1:
        
        print(numero,end=",")
    
    else:
        
        print(numero)

    indice_lista += 1

# print(len(numeros_cubo))

# print(numeros_cubo)

# print(numeros_cubo[0+1*2])