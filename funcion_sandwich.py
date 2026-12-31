def haz_sandwich(*ingredientes):

    print(f"\nEstamos preparando tu sandwich: ")

    for indice, ingrediente in enumerate(ingredientes, start=1):

        print(f"\n\t{indice}) {ingrediente}")

haz_sandwich('mayonesa', 'jamón')
haz_sandwich('mayonesa', 'jamón', 'chile', 'tomate')
haz_sandwich('mayonesa', 'jamón', 'queso')

print()