alimentos = ['camarones empanizados','costilla en chile seco','enchiladas rojas','hot dog']

amigo_alimentos = alimentos[:]

print("\nMis alimentos favoritos son:")
print(alimentos)

print("\nLas comidas favoritas de mi amigo son:")
print(amigo_alimentos)

print(amigo_alimentos[len(amigo_alimentos)-1])

print(f"Cantidad alimentos \"Mios\": {len(alimentos)}")
print(f"Cantidad alimentos \"Amigo\": {len(amigo_alimentos)}")

alimentos.insert(0,'Hamburguesa'.lower())
amigo_alimentos.append('Paleta Magnum'.lower())

print(alimentos)
print(amigo_alimentos)