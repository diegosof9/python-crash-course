pollo = {'tipo': 'pollo', 'dueño': 'sofi'}
perro = {'tipo': 'perro', 'dueño': 'diego armando'}
pez = {'tipo': 'pez', 'dueño': 'caro'}

mascotas = [pollo, perro, pez]

# print(mascotas)

for mascota in mascotas:

    print(f"\nMascota: {mascota['tipo'].title()}\
        \nDueño: {mascota['dueño'].title()}")

print()