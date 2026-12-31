def hacer_camisa(talla='l', texto_camisa='amo python'):

    print(f"\nEsta playera es talla: {talla.upper()}")
    print(f"Texto a imprimir en la playera: {texto_camisa.title()}")

hacer_camisa('l')
hacer_camisa('m')
hacer_camisa('m', 'amo a sofi')
hacer_camisa(texto_camisa='test')

print()