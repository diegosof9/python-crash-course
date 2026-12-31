def describe_mascota(tipo_animal, nombre_mascota):

    """Muestra información sobre la mascota."""
    print(f"\nTengo un(a) {tipo_animal}.")
    print(f"El nombre de mi {tipo_animal} es {nombre_mascota.title()}.")

describe_mascota("gallina", 'gansito')
describe_mascota('perrita', 'gloria')
describe_mascota('pez', 'alucard')

print()