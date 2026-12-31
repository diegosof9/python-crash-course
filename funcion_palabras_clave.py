def mascotas(tipo_animal, nombre_mascota):

    print(f"\nTengo un(a) {tipo_animal}.")
    print(f"El nombre de mi {tipo_animal} es {nombre_mascota.title()}.")

mascotas(nombre_mascota='teo', tipo_animal='perro')
mascotas(tipo_animal='perro', nombre_mascota='teo')


def mascotas(nombre_mascota, tipo_animal='perro'):

    print(f"\nTengo un {tipo_animal}.")
    print(f"El nombre de mi {tipo_animal} es {nombre_mascota.title()}.")

mascotas('volován')

print()