def hacer_carro(marca, modelo, **info_carro):

    info_carro['marca'] = marca
    info_carro['modelo'] = modelo

    return info_carro

carro_1 = hacer_carro('kia', 'forte', color = 'negro', precio = 350000, año = 2022)

print(carro_1)

print()

for c, v in carro_1.items():

    v = str(v)

    print(f"{c.title()}: {v.title()}")

print()