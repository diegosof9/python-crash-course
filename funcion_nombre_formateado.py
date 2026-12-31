def nombre_formateado(nombre_usuario, apellido_pat_usuario, apellido_mat_usuario='', id=1):

    if apellido_mat_usuario:

        nombre_completo = f"{id}.- {nombre_usuario} {apellido_pat_usuario} {apellido_mat_usuario}"

    else:

        nombre_completo = f"{id}.- {nombre_usuario} {apellido_pat_usuario}"

    return nombre_completo.title()

usuario_1 = nombre_formateado('sofía', 'hernández')
usuario_2 = nombre_formateado('diego armando', 'hernández', 'hernández', 2)

print(f"\nDatos del(la) usuario(a) es: {usuario_1}.")
print(f"\nDatos del(la) usuario(a) es: {usuario_2}.")

print()