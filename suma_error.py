while True:

    try:

        primer_numero = int(input("Ingresa el primer número: "))

        segundo_numero = int(input("Ingresa el segundo número: "))

    except ValueError:

        print("El valor ingresado no es número.")

    else:

        resultado = primer_numero + segundo_numero

        print(f"La suma de los dos números ingresados es: {resultado}")