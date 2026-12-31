mensaje_cliente = "Ingresa tu edad: "

edad_cliente = int(input(mensaje_cliente))
costo_entrada_cliente = 0

if edad_cliente > 12:

    costo_entrada_cliente = 15

elif edad_cliente >= 3 and edad_cliente <= 12:

    costo_entrada_cliente = 10

print(f"\nEl costo de tu entrada es: ${str(costo_entrada_cliente)}.00 pesos.\n")