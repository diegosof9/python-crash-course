def crear_persona(nombre_usuario, apellido_paterno_usuario):

    persona = {'nombre': nombre_usuario, 'apellido_paterno': apellido_paterno_usuario}

    return persona

hija = crear_persona('sofi', 'hernández')

print(hija)

for clave, valor in hija.items():

    print(f"\n{clave}: {valor.title()}")

print()