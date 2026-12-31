numero = int(input("Ingresa un número y te diré si es par o impar: ")) 

while numero <= 0:
    
    numero = int(input("Ingresa un número y te diré si es par o impar: ")) 

if numero % 2 == 0:

    print(f"\nEl número {numero} es par.")

else:

    print(f"\nEl número {numero} es impar.")

print()