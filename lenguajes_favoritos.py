lenguajes_favoritos = {
    'sofi': 'c',
    'caro': 'python',
    'diego': 'python',
    'irene': 'ruby', 
    'maricela': 'java',
    'juan ramón': 'c#',
    'sara': 'sql',
}

print(lenguajes_favoritos)

print(f"El lenguaje favorito de Carito es: {lenguajes_favoritos['caro'].upper()}\
    \nEl lenguaje favorito de Sofi es: {lenguajes_favoritos['sofi'].upper()}\
    \nEl lenguaje favorito de Diego es: {lenguajes_favoritos['diego'].upper()}")

print()

for nombre, lenguaje in lenguajes_favoritos.items():

    print(f"El lenguaje favorito de {nombre.title()} es: {lenguaje.upper()}")

print(len(lenguajes_favoritos))

print(type(lenguajes_favoritos))

# Imprimir solo las claves

print()

for clave in lenguajes_favoritos.keys():

    print(clave.title())

# Ejemplo condicional amigos

amigos = ['sara','daniela','caro','sofi']

for nombre in lenguajes_favoritos.keys():

    print(f"\nHola {nombre.title()}")

    if nombre in amigos:

        lenguaje_favorito = lenguajes_favoritos[nombre].title()

        print(f"\t{nombre.title()}, veo que amas {lenguaje_favorito}")

print()

# Encuentra persona

if 'mely' not in lenguajes_favoritos.keys():

    print(f"{'mely'.title()}, por favor tome nuestra encuesta.")

print()

# Claves con el método sorted()

for nombre in sorted(lenguajes_favoritos.keys()):

    print(f"{nombre.title()}, gracias por tomar la encuesta.")

print()

# Imprimir solo los valores

print("Los siguientes lenguajes fueron mencionados dentro de la encuesta:\n")

for lenguaje in sorted(set(lenguajes_favoritos.values())):

    print(f"\t- {lenguaje.title()}")