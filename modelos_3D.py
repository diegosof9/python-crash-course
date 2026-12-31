diseños_sin_imprimir = ['carcasa de teléfono', 'robot', 'llavero']
modelos_completos = []

elemento_lista = 0 #Para extraer el primer elemento de la lista (izquierda a derecha)

while diseños_sin_imprimir:

    diseño_actual = diseños_sin_imprimir.pop(elemento_lista)

    print(f"\nImprimiendo {diseño_actual.title()}")

    modelos_completos.append(diseño_actual)

print()

for no, diseño in enumerate(modelos_completos, start=1):

    print(f"{no}.- Se imprimió: {diseño.title()}")

print()