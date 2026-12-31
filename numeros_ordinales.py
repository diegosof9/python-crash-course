numeros_ordinales = []

for numero in range(1,10):

    numeros_ordinales.append(numero)

#print(numeros_ordinales)

for numero_ordinal in numeros_ordinales:

    if numero_ordinal == 1:

        print(f"{numero_ordinal}st")
     
    elif numero_ordinal == 2:

        print(f"{numero_ordinal}nd")
    
    elif numero_ordinal == 3:

        print(f"{numero_ordinal}rd")

    else:
        
        print(f"{numero_ordinal}th")