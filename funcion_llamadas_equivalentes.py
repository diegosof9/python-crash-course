def describe_mascota(nombre_mascota, tipo_animal='perro'):

    print(f"\nTengo un(a) {tipo_animal}.")
    print(f"El nombre de mi {tipo_animal} es {nombre_mascota.title()}.")

describe_mascota('teo')
describe_mascota(nombre_mascota='teo')

describe_mascota('gansito', 'gallina')
describe_mascota(nombre_mascota='dona', tipo_animal='tortuga')
describe_mascota(tipo_animal='tortuga', nombre_mascota='dona')

print()