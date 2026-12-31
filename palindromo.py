palabra = input("Ingresa una palabra: ")

if palabra == palabra[::-1]:
    print(f"La palabra {palabra} es un palíndromo")
else:
    print(f"La palabra {palabra} no es un palíndromo")