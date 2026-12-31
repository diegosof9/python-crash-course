glosario = {
    'variable': 'espacio en memoria de la computadora, la cual está definida por un tipo de dato y un valor asociado.',
    'lista': 'colección de elementos en un orden en particular, pueden ser cadenas de caractéres, números, incluso otras listas.',
    'for': 'tipo de bucle o iterador, el cual sirve para recorrer los elementos de un objeto iterable (listas, tuplas, diccionarios).',
    'if': 'es una estructura de control, la cual nos permite decidir que comportamiento o proceso ejecutará nuestro programa de acuerdo a ciertas condicionales.',
    'diccionario': 'es una estructura de datos que nos permite almacenar valores mediante pares: clave(key)-valor(value).',
}

for clave, valor in glosario.items():

    print(f"\n{clave.capitalize()}: {valor}")

print("\nCerrando la aplicación...\n")