def imprime_modelos(modelos_sin_imprimir, modelos_impresos):

    while modelos_sin_imprimir:

        modelo_actual = modelos_sin_imprimir.pop()

        print(f"\nImprimiendo modelo: {modelo_actual.title()}")

        modelos_impresos.append(modelo_actual)

    return modelos_impresos


def resumen_modelos_impresos(imprime_mod):

    for indice, muestra_modelo in enumerate(imprime_mod, start=1):

        print(f"\n{indice}.- Se imprimió: {muestra_modelo}")


modelos_sin_imprimir = ['carcasa de teléfono', 'robot', 'llavero']
modelos_impresos = []


imprime_resume_modelos = imprime_modelos(modelos_sin_imprimir, modelos_impresos)

resumen_modelos_impresos(imprime_resume_modelos)

print()