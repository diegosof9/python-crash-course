alimentos = ['camarones empanizados','costilla en chile seco','enchiladas rojas','hot dog']

contador_comida = 1

amigo_alimentos = alimentos[:]

amigo_alimentos.append('huevo con jamón')

alimentos.append('tacos de pastor')

print("\nLista de alimentos 1")

for alimento in alimentos:

    print(f"{contador_comida}.-{alimento.capitalize()}")

    contador_comida += 1

print("\nLista de alimentos 2")

for alimento in amigo_alimentos:

    print(f"*{alimento.capitalize()}")