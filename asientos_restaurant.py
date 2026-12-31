nombre_cliente = input("¿Cuál es tu nombre?: ")

mensaje_anfitrion = f"\nHola {nombre_cliente} bienvenido(a) al restaurant.\n\
¿Cuántas personas son?: "

grupo_cena = int(input(f"{mensaje_anfitrion}"))

if grupo_cena > 8:

    print("\nLo sentimos por el momento estamos llenos, tendrá que esperar por una mesa.")

else:

    print("\nMuy bien, tenemos una mesa dispuesta.")

print()