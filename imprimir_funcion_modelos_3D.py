def imprime_modelos(modelos_sin_imprimir, modelos_impresos):

    while modelos_sin_imprimir:

        modelo_actual = modelos_sin_imprimir.pop()

        print(f"Imprimiendo modelo: {modelo_actual.title()}")
        print()

        modelos_impresos.append(modelo_actual)

    return modelos_impresos


def resumen_modelos_impresos(imprime_mod):

    for indice, muestra_modelo in enumerate(imprime_mod, start=1):

        print(f"{indice}.- Se imprimió: {muestra_modelo}")
        print()