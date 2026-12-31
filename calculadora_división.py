try:    
    print(4/0)

except ZeroDivisionError:
    print("Error, no puedes dividir por cero!!")

print("\nDame dos números, y los dividiré.")
print("Ingrese 's' para salir.")

while True:

    primer_numero = input("\nPrimer número: ")
    
    if primer_numero == 's':
        break
    
    segundo_numero = input("\nSegundo número: ")

    if segundo_numero == 's':
        break

    try:
        respuesta = int(primer_numero) / int(segundo_numero)
    
    except ZeroDivisionError:
        print("Error, no puedes dividir por cero!!")

    else:
        print(respuesta)