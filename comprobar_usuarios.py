usuarios_actuales = ['carolina', 'melina', 'felicitas', 'lili', 'sofía', 'daniela']

usuarios_nuevos = ['mónica', 'lucia', 'SOFÍA', 'daniela', 'jesús', 'DANIELA', 'diego']

usuarios_actuales_mayusculas = []

usuarios_disponibles, usuarios_no_disponibles = 0, 0

for usuario_mayuscula in usuarios_actuales:

    usuarios_actuales_mayusculas.append(usuario_mayuscula.upper())

print()

for usuario_nuevo in usuarios_nuevos:

    if ((usuario_nuevo in usuarios_actuales) or (usuario_nuevo in usuarios_actuales_mayusculas)):

        print(f"El usuario(a) {usuario_nuevo} NO está disponible :(")
        usuarios_no_disponibles += 1

    else:

        print(f"El usuario(a) {usuario_nuevo} está disponible :)")
        usuarios_disponibles += 1

#print(usuarios_actuales_mayusculas)

print(f"\nCantidad de usuarios disponibles: {usuarios_disponibles}")
print(f"Cantidad de usuarios no disponibles: {usuarios_no_disponibles}\n")