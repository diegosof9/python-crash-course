numeros_cuadrados = [numero**2 for numero in range(1,11)]

print(numeros_cuadrados[-1])

for numero in numeros_cuadrados:
    
    if numero != numeros_cuadrados[-1]:

        print(numero,end=',')
    
    else:

        print(numero)