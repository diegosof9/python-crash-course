def ciudad_pais(ciudad, pais):

    ciudad_pais_formateado = f"\n{ciudad}, {pais}"

    return ciudad_pais_formateado.title()

contador = 1

while contador <= 3:

    contador += 1
    ciudad = input("\nIngresa una ciudad: ")
    pais = input(f"Ingresa el país al cual pertenece la ciudad {ciudad}: ")

    print(ciudad_pais(ciudad, pais))

print()