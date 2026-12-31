pizza = {
    'superficie': 'gruesa',
    'ingredientes': ['champiñones', 'extra queso'],
    }

#print(type(pizza))

#print(pizza)

print(f"\nOrdenaste una pizza superficie-{pizza['superficie']} "
"con los siguientes ingredientes:")

for ingrediente in pizza['ingredientes']:

    print(f"\t-{ingrediente}")

print()