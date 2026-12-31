rios = {'amazonas': 'brasil', 
        'nilo': 'egipto',
        'yangzi': 'china',
}

for rio, pais in rios.items():

    print(f"\nEl {rio.capitalize()} es el río más grande de {pais.capitalize()}.")

print("\n\tRÍOS")

for rio in rios.keys():

    print(f"\t\t-{rio.capitalize()}")

print("\n\tPAÍS")

for pais in rios.values():

    print(f"\t\t-{pais.capitalize()}")

print()